/* rank.c : stage B2: every expression over h, m and constants that matches the learned table and loses no words.
 * usage: rank table.txt words/FILE.w... */
#include "core.h"
#define NPT 40                 /* 32 table cells + 8 points with large m, which only tell expressions apart */
typedef struct { int32_t v[NPT]; uint8_t op; int32_t a, b; } E;
static E *ex; static int nex, capex; static int first[16];
static uint32_t *hs; static uint32_t hmask;
static uint64_t hashv(const int32_t *v, int n) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i < n; i++) h = (h ^ (uint32_t)v[i]) * 1099511628211ULL; return h; }
static void add(const E *e) {
  uint64_t h = hashv(e->v, NPT); uint32_t s = h & hmask;
  while (hs[s]) { if (!memcmp(ex[hs[s]-1].v, e->v, sizeof e->v)) return; s = (s + 1) & hmask; }
  if (nex == capex) return;
  ex[nex] = *e; hs[s] = ++nex;
}
static int32_t apply(int op, int32_t a, int32_t b) {
  switch (op) {
    case OP_ADD: return (uint32_t)a + b; case OP_SUB: return (uint32_t)a - b; case OP_MUL: return (uint32_t)a * b;
    case OP_SHL: return (uint32_t)a << (b & 31); case OP_SHR: return a >> (b & 31);
    case OP_AND: return a & b; case OP_OR: return a | b; case OP_XOR: return a ^ b;
    case OP_LT: return a < b; case OP_GT: return a > b; case OP_EQ: return a == b;
    case OP_MIN: return a < b ? a : b; case OP_MAX: return a > b ? a : b;
  }
  return a < 0 ? (int32_t)-(uint32_t)a : a;   /* abs */
}
static void show(char *o, int i) {
  const E *e = &ex[i];
  if (e->op == OP_CONST) sprintf(o, "%d", e->a);
  else if (e->op == OP_VAR) strcpy(o, e->a ? "m" : "h");
  else { char x[512], y[512]; show(x, e->a); if (e->op == OP_ABS) { sprintf(o, "abs(%s)", x); return; } show(y, e->b); sprintf(o, "%s(%s,%s)", opname[e->op], x, y); }
}
#define MD 4096
static uint32_t uw[200000]; static int nuw; static uint16_t idx[12][2*5240];
static void to_tree(int i, Tree *t) {
  const E *e = &ex[i]; Node *n = &t->a[t->n++];
  if (e->op == OP_CONST) { n->op = OP_CONST; n->val = e->a; }
  else if (e->op == OP_VAR) { n->op = OP_VAR; n->val = e->a ? V_m : V_h; }
  else { n->op = e->op; n->val = 0; to_tree(e->a, t); if (e->op != OP_ABS) to_tree(e->b, t); }
}
typedef struct { double sc; int sign, nodes; Tree t; } Res;
static Res top[600]; static int ntop;
static uint64_t *done_; static uint32_t dmask = (1u << 23) - 1; static long ncand, ninj;
static int32_t rowimg[2*5240];
static int darkonly; static long trunc_, longest;
#define CAP 3000000
static double score_blocks(const Strip *st, const int32_t *img) {   /* same as rows.c */
  int W = st->W; double sum = 0; long n = 0;
  for (int y = 0; y < 2; y++) for (int l = 0; l < 2; l++) for (int b0 = 8 + l; b0 + 512 <= W; b0 += 512) {
    const int32_t *r = img + y * W + b0;
    long mean = 0; for (int i = 0; i < 256; i++) mean += r[2*i]; mean /= 256;
    int hh[129] = {0};
    for (int i = 0; i < 256; i++) { long d = r[2*i] - mean; if (d < -64) d = -64; if (d > 64) d = 64; hh[d + 64]++; }
    int k = 0, a = 0; while ((a += hh[k]) * 2 < 256) k++;
    int bm = mean + k - 64;
    for (int i = 0; i < 256; i++, n++) sum += bits(r[2*i] - bm);
  }
  return sum / n;
}
static void consider(const Tree *t, int sign) {
  ncand++;
  code = bufA; cp = 0; comp(t, 0); e1(0xC3);
  int (*f)(int32_t *) = (int (*)(int32_t *))bufA;
  int32_t v[NVARS]; memset(v, 0, sizeof v);
  static const int pm_[12] = {0,1,2,3,5,9,17,33,64,129,500,1023};
  uint64_t h = 1469598103934665603ULL;
  for (int a = 0; a < 8; a++) for (int b = 0; b < 12; b++) { v[V_h] = a; v[V_m] = pm_[b]; h = (h ^ (uint32_t)f(v)) * 1099511628211ULL; }
  uint32_t s = h & dmask; while (done_[s]) { if (done_[s] == h) return; s = (s + 1) & dmask; } done_[s] = h;
  static uint32_t seenv[1 << 16]; static uint32_t stamp; stamp++;
  for (int b = 0; b < 1024; b++) for (int a = 0; a < 8; a++) {
    v[V_h] = a; v[V_m] = b; int r = f(v);
    if (r < -32768 || r >= 32768) return;
    if (seenv[r + 32768] == stamp) return;
    seenv[r + 32768] = stamp;
  }
  ninj++;
  static int32_t R[200000];
  for (int i = 0; i < nuw; i++) { v[V_h] = (uw[i] >> 24) & 7; v[V_m] = uw[i] & 0xffffff; R[i] = f(v); }
  double total = 0, worst = ntop == 600 ? top[599].sc : 1e18;
  for (int k = 0; k < nstrip; k++) {
    int W = strips[k].W;
    for (int y = 0; y < 2; y++) for (int x = 0; x < W; x++) {
      int p = x >= 2 ? rowimg[y*W+x-2] : 0, q = p + R[idx[k][y*W+x]];
      if (q < -65536) q = -65536; else if (q > 131071) q = 131071;
      rowimg[y*W+x] = q;
    }
    total += darkonly ? score_blocks(&strips[k], rowimg) / 6 : strips[k].weight * score_rows(&strips[k], rowimg);
    if (total > worst) return;
  }
  int p = ntop < 600 ? ntop++ : 599;
  while (p > 0 && top[p-1].sc > total) { top[p] = top[p-1]; p--; }
  top[p].sc = total; top[p].sign = sign; top[p].t = *t; top[p].nodes = t->n;
}
int main(int argc, char **argv) {
  int T[32]; FILE *f = fopen(argv[1], "r");
  for (int i = 0; i < 32; i++) if (fscanf(f, "%d", &T[i]) != 1) return 1;
  fclose(f);
  long count[32] = {0};
  bufA = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  for (int i = 0; i < (1 << 17); i++) lg[i] = log2f(1.0f + i);
  for (int a = 2; a < argc; a++) {
    FILE *g = fopen(argv[a], "rb"); uint32_t hdr[2]; if (fread(hdr, 4, 2, g) != 2) return 1;
    for (long i = 0; i < 2L * hdr[0]; i++) { uint32_t w; if (fread(&w, 4, 1, g) != 1) return 1; int m = w & 0xffffff; if (m < 4) count[((w >> 24) & 7) * 4 + m]++; }
    fclose(g);
  }
  capex = 6000000; setvbuf(stdout, 0, _IOLBF, 0); ex = malloc((size_t)capex * sizeof *ex); hmask = (1u << 25) - 1; hs = calloc(hmask + 1, 4);
  int pm[NPT], ph[NPT];
  for (int i = 0; i < 32; i++) { ph[i] = i / 4; pm[i] = i % 4; }
  for (int i = 32; i < NPT; i++) { ph[i] = i - 32; pm[i] = 17 + 13 * (i - 32); }
  E e;
  first[1] = 0;
  for (int k = 0; k < 2; k++) { for (int i = 0; i < NPT; i++) e.v[i] = k ? pm[i] : ph[i]; e.op = OP_VAR; e.a = k; e.b = 0; add(&e); }
  for (int c = -4; c <= 8; c++) { if (c > 4 && c < 8) continue; for (int i = 0; i < NPT; i++) e.v[i] = c; e.op = OP_CONST; e.a = c; add(&e); }
  first[3] = nex;
  for (int size = 3; size <= 7; size += 2) {
    first[size] = nex;
    for (int ls = 1; ls <= size - 2; ls += 2) {
      int rsz = size - 1 - ls;
      for (int i = first[ls]; i < first[ls + 2]; i++) for (int j = first[rsz]; j < first[rsz + 2]; j++)
        for (int op = OP_ADD; op <= OP_MAX; op++) {
          if ((op == OP_ADD || op == OP_MUL || op == OP_AND || op == OP_OR || op == OP_XOR || op == OP_EQ || op == OP_MIN || op == OP_MAX) && j < i) continue;
          if (nex == capex) continue;
          const int32_t *x = ex[i].v, *y = ex[j].v;
#define L(expr) for (int p = 0; p < NPT; p++) e.v[p] = (expr); break;
          switch (op) {
            case OP_ADD: L((uint32_t)x[p] + y[p]) case OP_SUB: L((uint32_t)x[p] - y[p]) case OP_MUL: L((uint32_t)x[p] * y[p])
            case OP_SHL: L((uint32_t)x[p] << (y[p] & 31)) case OP_SHR: L(x[p] >> (y[p] & 31)) case OP_AND: L(x[p] & y[p])
            case OP_OR: L(x[p] | y[p]) case OP_XOR: L(x[p] ^ y[p]) case OP_LT: L(x[p] < y[p]) case OP_GT: L(x[p] > y[p])
            case OP_EQ: L(x[p] == y[p]) case OP_MIN: L(x[p] < y[p] ? x[p] : y[p]) case OP_MAX: L(x[p] > y[p] ? x[p] : y[p])
          }
          e.op = op; e.a = i; e.b = j; add(&e);
        }
    }
    first[size + 2] = nex;
    printf("size %d: %d distinct expressions in total%s\n", size, nex, nex == capex ? " (memory limit)" : "");
  }
  {
    static const char *nm[10] = {"P1010009","P1010011","P1010013","P1010017","P1010018","P1010019","1993","P1010015","P1010014","P1010010"};
    nstrip = 10;
    for (int i = 0; i < 10; i++) { strips[i] = (Strip){nm[i], i < 6, i < 6 ? 1.0 / 3 : 0.25, 0, 2, 0}; load_strip(&strips[i], "words", getenv("SHUFFLE") != 0); }
    for (int k = 0; k < 10; k++) for (int i = 0; i < 2 * strips[k].W; i++) {
      uint32_t w = strips[k].w[i] & 0x07ffffffu & ~0u; w = (w & 0x07ffffff);
      int j = 0; while (j < nuw && uw[j] != w) j++;
      if (j == nuw) uw[nuw++] = w;
      idx[k][i] = j;
    }
    printf("distinct words in the rows: %d\n", nuw);
    if (getenv("DARK")) { darkonly = 1; nstrip = 6; printf("ranking on the six dark frames only\n"); }
  }
  int cells[32], K = 0;
  for (int i = 0; i < 32; i++) if (i % 4 <= 1 && count[i] >= 400) cells[K++] = i;
  printf("cells used (h,m,count,table):"); for (int c = 0; c < K; c++) printf(" (%d,%d,%ld,%d)", cells[c]/4, cells[c]%4, count[cells[c]], T[cells[c]]); printf("\n");
  int nb = first[7];
  int *slot = malloc(sizeof(int) << 25), *nxt = malloc(sizeof(int) * nex);
  memset(slot, 0, sizeof(int) << 25);
  int32_t key[32];
  for (int i = nex - 1; i >= 0; i--) {   /* chains of all expressions with equal values on the cells, smallest first */
    for (int c = 0; c < K; c++) key[c] = ex[i].v[cells[c]];
    uint32_t s = hashv(key, K) & hmask;
    for (;;) {
      if (!slot[s]) { slot[s] = i + 1; nxt[i] = -1; break; }
      int c = 0; while (c < K && ex[slot[s]-1].v[cells[c]] == key[c]) c++;
      if (c == K) { nxt[i] = slot[s] - 1; slot[s] = i + 1; break; }
      s = (s + 1) & hmask;
    }
  }
  done_ = calloc(dmask + 1, 8);
  for (int sign = 1; sign >= -1; sign -= 2) {
    for (int b = 0; b < nb; b++) for (int form = 0; form < 10; form++) {
      /* form 0 add, 1 sub, 2 xor, 3..9 add(mul(A,c),B) with c = 2..8 */
      int ok = 1;
      for (int c = 0; c < K && ok; c++) {
        int t = sign * T[cells[c]], bv = ex[b].v[cells[c]];
        if (form == 0) key[c] = t - bv; else if (form == 1) key[c] = t + bv; else if (form == 2) key[c] = t ^ bv;
        else { int mu = form - 1, d = t - bv; if (d % mu) ok = 0; else key[c] = d / mu; }
      }
      if (!ok) continue;
      uint32_t s = hashv(key, K) & hmask; int a = -1;
      while (slot[s]) { int c = 0; while (c < K && ex[slot[s]-1].v[cells[c]] == key[c]) c++; if (c == K) { a = slot[s] - 1; break; } s = (s + 1) & hmask; }
      int n = 0; for (; a >= 0 && n < CAP; a = nxt[a], n++) {
        Tree t; t.n = 0;
        if (form < 3) { Node *r = &t.a[t.n++]; r->op = form == 0 ? OP_ADD : form == 1 ? OP_SUB : OP_XOR; r->val = 0; to_tree(a, &t); to_tree(b, &t); }
        else { t.a[t.n++] = (Node){OP_ADD, 0}; t.a[t.n++] = (Node){OP_MUL, 0}; to_tree(a, &t); t.a[t.n++] = (Node){OP_CONST, form - 1}; to_tree(b, &t); }
        consider(&t, sign);
      }
      if (a >= 0) trunc_++; if (n > longest) longest = n;
    }
    printf("sign %+d done: %ld matching expressions, %ld distinct lossless ones so far (longest group %ld, truncated groups %ld)\n", sign, ncand, ninj, longest, trunc_);
    for (int i = 0; i < ntop && i < 20; i++) { char buf[2048]; print_node(buf, &top[i].t, 0); printf("  rank %d score %.4f sign %+d nodes %d  R = %s\n", i + 1, top[i].sc, top[i].sign, top[i].nodes, buf); }
  }
  FILE *out = fopen("runs/init_lossless.txt", "w");
  for (int i = 0; i < ntop; i++) { char buf[2048]; print_node(buf, &top[i].t, 0); fprintf(out, "P = W\nR = %s\nV = add(P,R)\nC0 = c0\nC1 = c1\n", buf); }
  fclose(out); printf("wrote %d lossless candidates\n", ntop);
  return 0;
}
