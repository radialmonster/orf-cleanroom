/* rows.c : learn value = prediction + T[h][min(m,3)] from rows 0 and 1 of dark frames (only left neighbours exist).
 * usage: rows [-shuffle] [-seed N] [-words DIR]
 */
#include "core.h"

#define NF 6
#define WID 4640
#define NE_ (8*4)
static int BLK = 256;
static const char *files[NF] = {"P1010009","P1010011","P1010013","P1010017","P1010018","P1010019"};
static Strip st[NF];

static double run_table(const Tree *pt, Fn pf, const int *T) {
  double sum = 0; long n = 0;
  static int32_t row[WID];
  int simple = pt->n == 1 ? pt->a[0].val : -1;
  int32_t v[NVARS + 2]; memset(v, 0, sizeof v);
  for (int s = 0; s < NF; s++) for (int y = 0; y < 2; y++) {
    const uint32_t *wp = st[s].w + y * WID;
    for (int x = 0; x < WID; x++) {
      int p;
      if (simple == V_W) p = x >= 2 ? row[x-2] : 0;
      else {
        v[V_W] = x >= 2 ? row[x-2] : 0; v[V_WW] = x >= 4 ? row[x-4] : 0; v[V_X1] = x >= 1 ? row[x-1] : 0;
        pf(v); p = v[V_P];
      }
      uint32_t w = wp[x]; int m = w & 0xffffff; if (m > 3) m = 3;
      int val = p + T[((w >> 24) & 7) * 4 + m];
      if (val < -1000000) val = -1000000; else if (val > 1000000) val = 1000000;
      row[x] = val;
    }
    for (int l = 0; l < 2; l++)
      for (int b0 = 8 + l; b0 + BLK * 2 <= WID; b0 += BLK * 2) {
        /* median of the block by partial selection on a histogram around its mean */
        long mean = 0; for (int i = 0; i < BLK; i++) mean += row[b0 + 2*i]; mean /= BLK;
        int hist[129] = {0};
        for (int i = 0; i < BLK; i++) { long d = row[b0 + 2*i] - mean; if (d < -64) d = -64; if (d > 64) d = 64; hist[d + 64]++; }
        int k = 0, acc = 0; while ((acc += hist[k]) * 2 < BLK) k++;
        int med = mean + k - 64;
        for (int i = 0; i < BLK; i++, n++) sum += bits(row[b0 + 2*i] - med);
      }
  }
  return sum / n;
}
static int distinct(const int *T) {
  char used[64] = {0};
  for (int i = 0; i < NE_; i++) { if (T[i] < -24 || T[i] >= 24 || used[T[i] + 24]) return 0; used[T[i] + 24] = 1; }
  return 1;
}
static void random_table(int *T) {
  int pool[48]; for (int i = 0; i < 48; i++) pool[i] = i - 24;
  for (int i = 0; i < NE_; i++) { int j = i + ri(48 - i); int t = pool[i]; pool[i] = pool[j]; pool[j] = t; T[i] = pool[i]; }
}
static double anneal(const Tree *pt, Fn pf, int *bestT, long iters, double t0) {
  int T[NE_], C[NE_]; memcpy(T, bestT, sizeof T);
  double cur, best;
  BLK = 256; best = run_table(pt, pf, bestT);
  BLK = 32; cur = run_table(pt, pf, T);
  for (long it = 0; it < iters; it++) {
    int want = it < iters / 4 ? 32 : it < iters / 2 ? 64 : it < 3 * iters / 4 ? 128 : 256;
    if (want != BLK) { BLK = want; cur = run_table(pt, pf, T); if (BLK == 256 && cur < best) { best = cur; memcpy(bestT, T, sizeof T); } }
    memcpy(C, T, sizeof C);
    int kind = ri(10);
    if (kind < 5) {
      int e = ri(NE_), val = ri(2) ? C[e] + ri(9) - 4 : ri(48) - 24;
      if (val < -24 || val >= 24 || val == C[e]) continue;
      for (int k = 0; k < NE_; k++) if (C[k] == val) C[k] = C[e];
      C[e] = val;
    } else if (kind < 7) { int a = ri(NE_), b = ri(NE_); int t = C[a]; C[a] = C[b]; C[b] = t; }
    else {
      int d = ri(9) - 4; if (!d) continue;
      if (kind < 9) { int m = ri(4); for (int h = 0; h < 8; h++) C[h*4+m] += d; }
      else { int h = ri(8); for (int m = 0; m < 4; m++) C[h*4+m] += d; }
      if (!distinct(C)) continue;
    }
    double sc = run_table(pt, pf, C);
    double temp = t0 * pow(0.002, (double)it / iters);
    if (sc < cur || (rnd() % 1000000) < 1e6 * exp((cur - sc) / temp)) {
      memcpy(T, C, sizeof T); cur = sc;
      if (BLK == 256 && sc < best) { best = sc; memcpy(bestT, C, sizeof C); }
    }
  }
  BLK = 256;
  return best;
}
static void print_table(const int *T) {
  printf("        m=0  m=1  m=2  m=3+\n");
  for (int h = 0; h < 8; h++) printf("  h=%d : %4d %4d %4d %4d\n", h, T[h*4], T[h*4+1], T[h*4+2], T[h*4+3]);
}
static Fn build_pred(const Tree *t) { code = bufA; cp = 0; comp(t, 0); store(V_P); e1(0xC3); return (Fn)bufA; }
static int follows(const Tree *t) {
  Fn f = build_pred(t); uint64_t save = rs; rs = 99; int ok = 1;
  for (int i = 0; i < 40 && ok; i++) {
    int32_t a[NVARS], b[NVARS]; memset(a, 0, sizeof a);
    a[V_W] = 1000 + ri(1 << (2 + i % 8)); a[V_WW] = 1000 + ri(1 << (2 + i % 8)); a[V_X1] = 1000 + ri(1 << (2 + i % 8));
    memcpy(b, a, sizeof a); int K = 4 * (2 * i + 3); b[V_W] += K; b[V_WW] += K; b[V_X1] += K;
    f(a); f(b); ok = b[V_P] - a[V_P] == K;
  }
  rs = save; return ok;
}

int main(int argc, char **argv) {
  int shuffle = 0; uint64_t seed = 1; const char *dir = "words"; long iters = 40000;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "-shuffle")) shuffle = 1; else if (!strcmp(argv[i], "-words")) dir = argv[++i];
    else if (!strcmp(argv[i], "-seed")) seed = atol(argv[++i]); else if (!strcmp(argv[i], "-iters")) iters = atol(argv[++i]);
  }
  setvbuf(stdout, 0, _IOLBF, 0);
  bufA = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  for (int i = 0; i < (1 << 17); i++) lg[i] = log2f(1.0f + i);
  for (int i = 0; i < NF; i++) { st[i] = (Strip){files[i], 1, 1.0, WID, 2, 0}; load_strip(&st[i], dir, shuffle); }
  /* predictions: the three left neighbours and every single-operator combination that follows them */
  static Tree P[64]; int np = 0; const int nb[3] = {V_W, V_WW, V_X1};
  for (int i = 0; i < 3; i++) P[np++] = (Tree){1, {{OP_VAR, nb[i]}}};
  const int ops[2] = {OP_MIN, OP_MAX};
  for (int o = 0; o < 2; o++) for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++)
    P[np++] = (Tree){3, {{ops[o], 0}, {OP_VAR, nb[i]}, {OP_VAR, nb[j]}}};
  for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++)   /* two operators: average of a pair */
    P[np++] = (Tree){5, {{OP_SHR, 0}, {OP_ADD, 0}, {OP_VAR, nb[i]}, {OP_VAR, nb[j]}, {OP_CONST, 1}}};
  rs = seed * 0x2545F4914F6CDD1DULL + 7; for (int i = 0; i < 20; i++) rnd();
  char buf[4096]; int bt[NE_]; double b = 1e9; int bi = 0;
  for (int i = 0; i < np; i++) {
    if (!follows(&P[i])) continue;
    int T[NE_]; random_table(T);
    Fn f = build_pred(&P[i]);
    double sc = anneal(&P[i], f, T, i == 0 ? iters : iters / 8, 0.3);
    print_node(buf, &P[i], 0); printf("prediction %-18s score %.4f\n", buf, sc);
    if (sc < b) { b = sc; bi = i; memcpy(bt, T, sizeof T); print_table(bt); }
  }
  Fn f = build_pred(&P[bi]);
  for (int k = 0; k < 4; k++) {
    int T[NE_]; random_table(T); double sc = anneal(&P[bi], f, T, iters / 4, 0.3);
    printf("restart %d score %.4f\n", k, sc); print_table(T);
    if (sc < b) { b = sc; memcpy(bt, T, sizeof T); }
  }
  b = anneal(&P[bi], f, bt, iters, 0.03);
  print_node(buf, &P[bi], 0); printf("FINAL prediction %s score %.4f\nTABLE\n", buf, b); print_table(bt);
  return 0;
}
