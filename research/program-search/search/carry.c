/* carry.c : stage D. Exhaustive search for how a carried value enters the residual and how it is updated.
 * usage: carry phase part nparts infile      (words in ./words)
 */
#include "core.h"
#define NF 6
#define WID 4640
static const char *files[NF] = {"P1010009","P1010011","P1010013","P1010017","P1010018","P1010019"};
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
/* ---- score ---- */
static double decode_score(Fn fn, double cutoff) {
  static int32_t row[WID];
  int32_t v[NVARS + 2]; memset(v, 0, sizeof v);
  double total = 0;
  static int head[NF * 2][24];
  for (int s = 0; s < NF; s++) {
    double sum = 0; long n = 0;
    for (int y = 0; y < 2; y++) {
      const uint32_t *wp = st[s].w + y * WID; int32_t c[2] = {0, 0};
      for (int x = 0; x < WID; x++) {
        uint32_t w = wp[x];
        v[V_h] = (w >> 24) & 7; v[V_m] = w & 0xffffff; v[V_long] = (w >> 27) & 1; v[V_c0] = c[x & 1];
        if ((x + 7 * y) % 101 == 0) {          /* no wasted words, in this real state */
          static const int off[8] = {0,1,2,3,8,32,128,512};
          int base = v[V_m] > 4 ? v[V_m] - 4 : 0, mm = v[V_m], hh_ = v[V_h];
          int32_t out[64];
          for (int k = 0; k < 64; k++) {
            v[V_h] = k & 7; v[V_m] = base + off[k >> 3]; fn(v); out[k] = v[V_R];
            for (int j = 0; j < k; j++) if (out[j] == out[k]) return 99;
          }
          v[V_h] = hh_; v[V_m] = mm;
        }
        fn(v);
        int val = (x >= 2 ? row[x-2] : 0) + v[V_R];
        if (val < -65536) val = -65536; else if (val > 131071) val = 131071;
        row[x] = val; c[x & 1] = v[TMP0];
      }
      for (int i = 0; i < 24; i++) head[2*s+y][i] = row[i];
      for (int l = 0; l < 2; l++) for (int b0 = l; b0 + 512 <= WID; b0 += 512) {
        long mean = 0; for (int i = 0; i < 256; i++) mean += row[b0 + 2*i]; mean /= 256;
        int hh[129] = {0};
        for (int i = 0; i < 256; i++) { long d = row[b0 + 2*i] - mean; if (d < -64) d = -64; if (d > 64) d = 64; hh[d + 64]++; }
        int k = 0, a = 0; while ((a += hh[k]) * 2 < 256) k++;
        int bm = mean + k - 64;
        for (int i = 0; i < 256; i++, n++) { int q = row[b0 + 2*i]; sum += q < 0 || q > 65535 ? 16.0 : bits(q - bm); }
      }
    }
    total += 0.5 * sum / n / NF;
    if (total > cutoff) return 99;   /* both parts are non-negative: cannot get better */
  }
  int all[NF * 2 * 24], na = 0;
  for (int s = 0; s < 2 * NF; s++) for (int i = 0; i < 24; i++) all[na++] = head[s][i];
  for (int i = 1; i < na; i++) { int q = all[i], j = i; while (j && all[j-1] > q) { all[j] = all[j-1]; j--; } all[j] = q; }
  double h = 0; for (int i = 0; i < na; i++) { int q = all[i]; h += q < 0 || q > 65535 ? 16.0 : bits(q - all[na/2]); }
  return total + 0.5 * h / na;
}
static Fn build_carry(const Tree *R, const Tree *G) {
  code = bufA; cp = 0; comp(R, 0); store(V_R); comp(G, 0); store(TMP0); e1(0xC3); return (Fn)bufA;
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
/* ---- candidates ---- */
typedef struct { double sc; Tree R, G, E; } Res;
#define KEEP 40
static Res top[KEEP]; static int ntop;
static void keep(double sc, const Tree *R, const Tree *g, const Tree *E) {
  if (ntop == KEEP && sc >= top[KEEP-1].sc) return;
  /* one entry per (E,R): best update rule */
  for (int i = 0; i < ntop; i++) if (top[i].R.n == R->n && !memcmp(top[i].R.a, R->a, R->n * sizeof(Node))) {
    if (top[i].sc <= sc) return;
    memmove(top + i, top + i + 1, (ntop - i - 1) * sizeof(Res)); ntop--; break;
  }
  int p = ntop < KEEP ? ntop++ : KEEP - 1;
  while (p > 0 && top[p-1].sc > sc) { top[p] = top[p-1]; p--; }
  top[p].sc = sc; top[p].R = *R; top[p].G = *g; top[p].E = *E;
}
static void dump(FILE *f) {
  char a[4096], b[4096], c[4096];
  for (int i = 0; i < ntop; i++) {
    print_node(a, &top[i].R, 0); print_node(b, &top[i].G, 0); print_node(c, &top[i].E, 0);
    fprintf(f, "score %.5f\nE = %s\nP = W\nR = %s\nV = add(P,R)\nC0 = %s\nC1 = c1\n", top[i].sc, c, a, b);
  }
}
int main(int argc, char **argv) {
  int phase = atoi(argv[1]), part = atoi(argv[2]), nparts = atoi(argv[3]);
  bufA = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  bufB = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  for (int i = 0; i < (1 << 17); i++) lg[i] = log2f(1.0f + i);
  for (int i = 0; i < NF; i++) { st[i] = (Strip){files[i], 1, 1.0, WID, 2, 0}; load_strip(&st[i], "words", 0); }
  setvbuf(stdout, 0, _IOLBF, 0);
  enumerate_g(phase == 1 ? 3 : 5);
  /* read E expressions */
  static Tree E[2000]; int ne = 0; char line[8192];
  FILE *f = fopen(argv[4], "r"); if (!f) { perror(argv[4]); return 1; }
  const char *key = phase == 1 ? "R = " : "E = ";
  static Tree sel[64]; static Tree selR[64]; int nsel = 0;
  while (fgets(line, sizeof line, f)) {
    if (phase == 1 && !strncmp(line, key, 4) && ne < 2000) { E[ne].n = 0; parse(line + 4, &E[ne]); ne++; }
    if (phase == 2 && !strncmp(line, "E = ", 4) && nsel < 12) { sel[nsel].n = 0; parse(line + 4, &sel[nsel]); if (!fgets(line, sizeof line, f) || !fgets(line, sizeof line, f)) break; selR[nsel].n = 0; parse(line + 4, &selR[nsel]); nsel++; }
  }
  fclose(f);
  if (phase == 1) {
    /* one E (the smallest) per behaviour on m = 0,1 */
    static uint64_t sig[2000]; static Tree U[2000]; int nu = 0;
    for (int i = 0; i < ne; i++) {
      code = bufB; cp = 0; comp(&E[i], 0); e1(0xC3); int (*g)(int32_t *) = (int (*)(int32_t *))bufB;
      int32_t v[NVARS]; memset(v, 0, sizeof v); uint64_t h = 1469598103934665603ULL;
      for (int a = 0; a < 8; a++) for (int m = 0; m < 2; m++) { v[V_h] = a; v[V_m] = m; h = (h ^ (uint32_t)g(v)) * 1099511628211ULL; }
      int j = 0; while (j < nu && sig[j] != h) j++;
      if (j == nu) { sig[nu] = h; U[nu++] = E[i]; } else if (E[i].n < U[j].n) U[j] = E[i];
    }
    if (part == 0) printf("phase 1: %d candidates E, %d distinct low-m behaviours, %d update expressions\n", ne, nu, ng);
    const int F = 6, GG = 5, O = 5;
    Tree fm[6] = { T1(V_m), T2(OP_ADD, T1(V_m), T1(V_c0)), T2(OP_SUB, T1(V_m), T1(V_c0)), T2(OP_XOR, T1(V_m), T1(V_c0)),
                   T2(OP_OR, T1(V_m), T1(V_c0)), T2(OP_ADD, T1(V_m), T2(OP_ADD, T1(V_c0), TC(1))) };
    Tree gc[5] = { TC(0), T1(V_c0), T2(OP_SHL, T1(V_c0), TC(1)), T2(OP_SHL, T1(V_c0), TC(2)), T2(OP_SHL, T1(V_c0), TC(3)) };
    long job = 0; double best = 99;
    for (int u = 0; u < nu; u++) for (int a = 0; a < F; a++) for (int b = 0; b < GG; b++) for (int o = 0; o < O; o++, job++) {
      if ((a == 0 && b == 0) || job % nparts != part) continue;
      Tree Em = subst_m(&U[u], &fm[a]);
      Tree R = T2(OP_ADD, Em, T2(OP_ADD, gc[b], TC(4 * o - 8)));
      if (R.n > MAXN - 2) continue;
      for (int k = 0; k < ng; k++) {
        Fn fn = build_carry(&R, &G[k]);
        double sc = decode_score(fn, ntop == KEEP ? top[KEEP-1].sc : 4.0);
        if (sc < 90) keep(sc, &R, &G[k], &U[u]);
        if (sc < best) { best = sc; char x[4096], y[4096]; print_node(x, &R, 0); print_node(y, &G[k], 0); printf("score %.4f  R = %s  c0' = %s\n", sc, x, y); }
      }
    }
  } else {
    if (part == 0) printf("phase 2: %d (E,R) pairs, %d update expressions\n", nsel, ng);
    long job = 0; double best = 99;
    for (int s = 0; s < nsel; s++) for (int k = 0; k < ng; k++, job++) {
      if (job % nparts != part) continue;
      Fn fn = build_carry(&selR[s], &G[k]);
      double sc = decode_score(fn, ntop == KEEP ? top[KEEP-1].sc : 4.0);
      if (sc < 90) keep(sc, &selR[s], &G[k], &sel[s]);
      if (sc < best) { best = sc; char x[4096], y[4096]; print_node(x, &selR[s], 0); print_node(y, &G[k], 0); printf("score %.4f  R = %s  c0' = %s\n", sc, x, y); }
    }
  }
  printf("RESULTS\n"); dump(stdout);
  return 0;
}
