/* refine.c : stages E3 (shift) and E4 (wrap): search for the update rule of the carried value, on rows 0 and 1. */
#include "core.h"
#define NF 10
#define WID 4640
static const char *files[NF] = {"P1010009","P1010011","P1010013","P1010017","P1010018","P1010019","1993","P1010015","P1010014","P1010010"};
#define NDARK 6
#define MW 5240
static Strip st[NF];

/* ---- build small trees ---- */
static Tree T1(int var) { Tree t = {1, {{OP_VAR, var}}}; return t; }
static Tree TC(int c) { Tree t = {1, {{OP_CONST, c}}}; return t; }
static Tree T2(int op, Tree a, Tree b) {
  Tree t; t.n = 1; t.a[0].op = op; t.a[0].val = 0;
  memcpy(t.a + 1, a.a, a.n * sizeof(Node)); t.n += a.n;
  memcpy(t.a + t.n, b.a, b.n * sizeof(Node)); t.n += b.n;
  return t;
}
static Tree subst_m(const Tree *e, const Tree *f) {
  Tree o; o.n = 0;
  for (int i = 0; i < e->n; i++) {
    if (e->a[i].op == OP_VAR && e->a[i].val == V_m) { memcpy(o.a + o.n, f->a, f->n * sizeof(Node)); o.n += f->n; }
    else o.a[o.n++] = e->a[i];
  }
  return o;
}
/* ---- one scorer for both searches ---- */
static double score(const Ind *c, double cutoff) {
  Fn val = build_value(c), fn = build(c);
  static int32_t row[2][MW];
  int32_t v[NVARS + 2];
  static int head[NDARK * 2][24];
  double total = 0;
  static const int order[NF] = {6,7,8,9,0,1,2,3,4,5};
  for (int oi = 0; oi < NF; oi++) {
    int s = order[oi];
    int W = st[s].W;
    for (int y = 0; y < 2; y++) {
      const uint32_t *wp = st[s].w + y * W; int32_t c0[2] = {0, 0}, c1[2] = {0, 0};
      memset(v, 0, sizeof v); v[V_hasW] = 1;
      for (int x = 0; x < W; x++) {
        uint32_t w = wp[x]; int l = x & 1;
        v[V_h] = (w >> 24) & 7; v[V_m] = w & 0xffffff; v[V_long] = (w >> 27) & 1; v[V_c0] = c0[l]; v[V_c1] = c1[l];
        v[V_W] = x >= 2 ? row[y][x-2] : 0;
        if ((x + 7 * y) % 101 == 0) {          /* no wasted words, in this real state */
          static const int off[8] = {0,1,2,3,8,32,128,512};
          int32_t a[NVARS + 2], out[64]; int base = v[V_m] > 4 ? v[V_m] - 4 : 0;
          for (int k = 0; k < 64; k++) {
            memcpy(a, v, sizeof a); a[V_h] = k & 7; a[V_m] = base + off[k >> 3]; val(a); out[k] = a[V_V];
            for (int j = 0; j < k; j++) if (out[j] == out[k]) return 99;
          }
        }
        fn(v);
        row[y][x] = v[V_V]; c0[l] = v[V_c0]; c1[l] = v[V_c1];
      }
    }
    if (s < NDARK) {
      double sum = 0; long n = 0;
      for (int y = 0; y < 2; y++) {
        for (int i = 0; i < 24; i++) head[2*s+y][i] = row[y][i];
        for (int l = 0; l < 2; l++) for (int b0 = l; b0 + 512 <= W; b0 += 512) {
          long mean = 0; for (int i = 0; i < 256; i++) mean += row[y][b0 + 2*i]; mean /= 256;
          int hh[129] = {0};
          for (int i = 0; i < 256; i++) { long d = row[y][b0 + 2*i] - mean; if (d < -64) d = -64; if (d > 64) d = 64; hh[d + 64]++; }
          int k = 0, a = 0; while ((a += hh[k]) * 2 < 256) k++;
          int bm = mean + k - 64;
          for (int i = 0; i < 256; i++, n++) { int q = row[y][b0 + 2*i]; sum += q < 0 || q > 65535 ? 16.0 : bits(q - bm); }
        }
      }
      total += 0.5 * sum / n / NDARK;
      if (s == NDARK - 1) {
        int all[NDARK * 2 * 24], na = 0;
        for (int i = 0; i < 2 * NDARK; i++) for (int k = 0; k < 24; k++) all[na++] = head[i][k];
        for (int i = 1; i < na; i++) { int q = all[i], j = i; while (j && all[j-1] > q) { all[j] = all[j-1]; j--; } all[j] = q; }
        double h = 0; for (int i = 0; i < na; i++) { int q = all[i]; h += q < 0 || q > 65535 ? 16.0 : bits(q - all[na/2]); }
        total += 0.5 * h / na;
      }
    } else {
      double a = 0, b = 0, out = 0; long n = 0;
      for (int x = 0; x + 1 < W; x += 2, n++) { a += bits(row[0][x+1] - row[1][x]); b += bits(row[0][x] - row[1][x+1]); }
      for (int y = 0; y < 2; y++) for (int x = 0; x < W; x++) if (row[y][x] < 0 || row[y][x] > 65535) out += 16.0;
      total += 0.25 * ((a < b ? a : b) / n + out / (2 * W));
    }
    if (total > cutoff) return 99;
  }
  return total;
}
/* ---- update expressions ---- */
static Tree *G; static int ng, capg; static uint64_t *gs;  static uint32_t gmask = (1u << 24) - 1;
#define NPR 64
static int32_t pr[NPR][4];
static void add_g(const Tree *t) {
  code = bufB; cp = 0; comp(t, 0); e1(0xC3); int (*f)(int32_t *) = (int (*)(int32_t *))bufB;
  int32_t v[NVARS]; memset(v, 0, sizeof v); uint64_t h = 1469598103934665603ULL; int uses = 0, first_ = 0;
  for (int i = 0; i < NPR; i++) {
    v[V_R] = pr[i][0]; v[V_m] = pr[i][1]; v[V_h] = pr[i][2]; v[V_c0] = pr[i][3];
    int r = f(v); if (i == 0) first_ = r; else if (r != first_) uses = 1;
    h = (h ^ (uint32_t)r) * 1099511628211ULL;
  }
  if (!uses) return;
  uint32_t s = h & gmask; while (gs[s]) { if (gs[s] == h) return; s = (s + 1) & gmask; } gs[s] = h;
  if (ng == capg) { capg = capg ? capg * 2 : 4096; G = realloc(G, capg * sizeof(Tree)); }
  G[ng++] = *t;
}
static void enumerate_g(int maxsize) {
  static Tree leaf[16]; int nl = 0;
  leaf[nl++] = T1(V_R); leaf[nl++] = T1(V_m); leaf[nl++] = T1(V_h); leaf[nl++] = T1(V_c0);
  for (int c = 1; c <= 8; c++) leaf[nl++] = TC(c);
  gs = calloc(gmask + 1, 8);
  uint64_t save = rs; rs = 777;
  for (int i = 0; i < NPR; i++) { pr[i][0] = ri(2) ? ri(33) - 16 : ri(401) - 200; pr[i][1] = ri(2) ? ri(4) : ri(200); pr[i][2] = ri(8); pr[i][3] = ri(2) ? ri(3) - 1 : ri(65) - 32; }
  rs = save;
  for (int i = 0; i < nl; i++) add_g(&leaf[i]);
  for (int a = 0; a < nl; a++) for (int b = 0; b < nl; b++) for (int op = OP_ADD; op <= OP_MAX; op++) { Tree t = T2(op, leaf[a], leaf[b]); add_g(&t); }
  int n3 = ng;
  if (maxsize >= 5) for (int i = 0; i < n3; i++) if (G[i].n == 3) for (int b = 0; b < nl; b++) for (int op = OP_ADD; op <= OP_MAX; op++) {
    Tree x = G[i], t = T2(op, x, leaf[b]); add_g(&t);
    if (op == OP_SUB || op == OP_SHL || op == OP_SHR || op == OP_LT || op == OP_GT) { x = G[i]; t = T2(op, leaf[b], x); add_g(&t); }
  }
}

#define KEEP 60
typedef struct { double sc; Ind c; } Res;
static Res top[KEEP]; static int ntop;
static void keep(const Ind *c, double sc) {
  if (sc >= 90 || (ntop == KEEP && sc >= top[KEEP-1].sc)) return;
  for (int i = 0; i < ntop; i++) if (fabs(top[i].sc - sc) < 1e-9) { if (nodes(c) < nodes(&top[i].c)) top[i].c = *c; return; }
  int p = ntop < KEEP ? ntop++ : KEEP - 1;
  while (p > 0 && top[p-1].sc > sc) { top[p] = top[p-1]; p--; }
  top[p].sc = sc; top[p].c = *c;
}
static void show(const Ind *c, double sc) {
  char r[4096], a[4096], b[4096]; print_node(r, &c->t[T_R], 0); print_node(a, &c->t[T_C0], 0); print_node(b, &c->t[T_C1], 0);
  printf("score %.5f nodes %d  R = %s  C0 = %s  C1 = %s\n", sc, nodes(c), r, a, b);
}
static void save(const char *path) {
  FILE *f = fopen(path, "w");
  for (int i = 0; i < ntop; i++) { top[i].c.fit = top[i].sc; top[i].c.data = top[i].sc; print_ind(f, &top[i].c); }
  fclose(f);
}

static void load_E(Tree *E) {   /* the best E of stage D, as printed by carry.c */
  FILE *f = fopen("runs/d1_merged.txt", "r"); if (!f) { perror("runs/d1_merged.txt"); exit(1); }
  char line[8192]; E->n = 0;
  while (fgets(line, sizeof line, f)) if (!strncmp(line, "E = ", 4)) { parse(line + 4, E); break; }
  fclose(f);
}
int main(int argc, char **argv) {
  /* refine shift|wrap part nparts out */
  rowmode = 1;
  bufA = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  bufB = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  for (int i = 0; i < (1 << 17); i++) lg[i] = log2f(1.0f + i);
  for (int i = 0; i < NF; i++) { st[i] = (Strip){files[i], i < NDARK, 1.0, 0, 2, 0}; load_strip(&st[i], "words", getenv("SHUFFLE") != 0); }
  setvbuf(stdout, 0, _IOLBF, 0);
  Ind base; memset(&base, 0, sizeof base);
  base.t[T_P] = T1(V_W); base.t[T_V] = T2(OP_ADD, T1(V_P), T1(V_R)); base.t[T_C0] = T1(V_c0); base.t[T_C1] = T1(V_c1);
  if (!strcmp(argv[1], "wrap")) {
    int part = atoi(argv[2]), nparts = atoi(argv[3]);
    enumerate_g(3);
    Tree E; load_E(&E);
    Tree leaf[12]; int nl = 0; leaf[nl++] = T1(V_R); leaf[nl++] = T1(V_m); leaf[nl++] = T1(V_h); leaf[nl++] = T1(V_c0);
    for (int n = 1; n <= 8; n++) leaf[nl++] = TC(n);
    Ind c = base; c.t[T_R] = T2(OP_ADD, E, T2(OP_ADD, T2(OP_SHL, T1(V_c0), TC(2)), TC(4)));
    double best = 99; long job = 0, all = (long)ng * 13 * 12 * 12 * 8;
    printf("update rules in this stage: %ld\n", all);
    for (int a = 0; a < ng; a++) for (int b = 0; b < nl; b++) for (int n = 0; n < nl; n++) for (int op = OP_ADD; op <= OP_MAX; op++) for (int k = 1; k <= 8; k++, job++) {
      if (job % nparts != part) continue;
      if (part == 0 && job % 400000 == 0) { printf("progress %ld of %ld\n", job, all); save(argv[4]); }
      c.t[T_C0] = T2(OP_SHR, T2(OP_ADD, T2(op, G[a], leaf[n]), leaf[b]), TC(k));
      double sc = score(&c, ntop == KEEP ? top[KEEP-1].sc : 3.6);
      keep(&c, sc);
      if (sc < best) { best = sc; show(&c, sc); save(argv[4]); }
    }
    save(argv[4]);
    printf("finished\n");
  } else if (!strcmp(argv[1], "shift")) {
    int part = atoi(argv[2]), nparts = atoi(argv[3]);
    enumerate_g(5);
    Tree E; load_E(&E);
    double best = 99; long job = 0;
    for (int k = 0; k < ng; k++) for (int q = 1; q <= 8; q++) for (int sh = 1; sh <= 2; sh++) for (int o = 0; o <= 4; o += 4, job++) {
      if (job % nparts != part) continue;
      Ind c = base; c.t[T_R] = T2(OP_ADD, E, T2(OP_ADD, T2(OP_SHL, T1(V_c0), TC(sh)), TC(o))); c.t[T_C0] = T2(OP_SHR, G[k], TC(q));
      double sc = score(&c, ntop == KEEP ? top[KEEP-1].sc : 5.45);
      keep(&c, sc);
      if (sc < best) { best = sc; show(&c, sc); }
      if (part == 0 && job % 100000 == 0) { printf("progress %ld of %ld\n", job, (long)ng * 32); save(argv[4]); }
    }
    save(argv[4]);
    printf("finished\n");
  }
  return 0;
}
