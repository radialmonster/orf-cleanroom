/* tree.c : stage I: grow the prediction one if-branch at a time. */
#include "core_big.h"


#define BW 6
static Ind beam[BW], nxt_[BW]; static int nbeam, nnext;
static uint64_t tried[1 << 23];
static int already(const Ind *c) {
  uint64_t h = 1469598103934665603ULL; const Tree *t = &c->t[T_P];
  for (int i = 0; i < t->n; i++) h = (h ^ ((uint32_t)t->a[i].val * 64 + t->a[i].op)) * 1099511628211ULL;
  uint32_t s = h & ((1u << 23) - 1); int n = 0;
  while (tried[s] && n++ < 64) { if (tried[s] == h) return 1; s = (s + 1) & ((1u << 23) - 1); }
  tried[s] = h; return 0;
}
static void offer(Ind *c) {
  if (already(c)) return;
  evaluate(c, nnext == BW ? nxt_[BW-1].fit : 1e9);
  if (c->data >= 90 || (nnext == BW && c->fit >= nxt_[BW-1].fit)) return;
  for (int i = 0; i < nnext; i++) if (fabs(nxt_[i].data - c->data) < 1e-9) {
    if (c->fit >= nxt_[i].fit) return;
    memmove(nxt_ + i, nxt_ + i + 1, (nnext - i - 1) * sizeof(Ind)); nnext--; break;
  }
  int p = nnext < BW ? nnext++ : BW - 1;
  while (p > 0 && nxt_[p-1].fit > c->fit) { nxt_[p] = nxt_[p-1]; p--; }
  nxt_[p] = *c;
}
static long editno; static int part = 0, nparts = 1;
static __attribute__((unused)) void try_edit(const Ind *x, int i, int j, const Node *src, int len) {
  if (editno++ % nparts != part) return;
  Ind c = *x;
  if (splice(&c.t[T_P], i, j, src, len)) offer(&c);
}

static Tree conds[2000], leaves[2000]; static int ncond, nleaf;
static void load_list(const char *path, Tree *out, int *n) {
  FILE *f = fopen(path, "r"); if (!f) { perror(path); exit(1); }
  char line[512]; while (fgets(line, sizeof line, f)) { out[*n].n = 0; parse(line, &out[*n]); (*n)++; } fclose(f);
}
/* keep only leaves that follow their neighbours and behave differently from each other */
static void filter_leaves(void) {
  int m = 0; static uint64_t seen[2000]; uint64_t save = rs; rs = 5;
  static int32_t pr[40][NVARS];
  for (int i = 0; i < 40; i++) { memset(pr[i], 0, sizeof pr[i]); for (int n = 0; n < NNB; n++) pr[i][FIRSTNB + n] = 1000 + ri(1 << (2 + i % 8)); }
  for (int l = 0; l < nleaf; l++) {
    code = bufB; cp = 0; comp(&leaves[l], 0); e1(0xC3); int (*f)(int32_t *) = (int (*)(int32_t *))bufB;
    uint64_t h = 1469598103934665603ULL; int ok = 1;
    for (int i = 0; i < 40; i++) {
      int32_t a[NVARS]; memcpy(a, pr[i], sizeof a); int x = f(a); int K = 4 * (2 * i + 3);
      for (int n = 0; n < NNB; n++) a[FIRSTNB + n] += K;
      if (f(a) - x != K) ok = 0;
      h = (h ^ (uint32_t)x) * 1099511628211ULL;
    }
    for (int j = 0; j < m && ok; j++) if (seen[j] == h) ok = 0;
    if (ok) { seen[m] = h; leaves[m++] = leaves[l]; }
  }
  nleaf = m; rs = save;
}
static int positions(const Tree *t, int i, int *out, int n) {   /* root and every branch of every if */
  out[n++] = i;
  if (t->a[i].op == OP_IF) { int a = i + 1, b = span(t, a), d = span(t, b); n = positions(t, b, out, n); n = positions(t, d, out, n); }
  return n;
}
static void all_edits(const Ind *x) {
  const Tree *tr = &x->t[T_P];
  int pos[64]; int np = positions(tr, 0, pos, 0);
  for (int p = 0; p < np && !getenv("GROWONLY"); p++) {      /* replace a branch by a leaf, drop an if, replace a condition */
    int i = pos[p], j = span(tr, i);
    for (int l = 0; l < nleaf; l++) try_edit(x, i, j, leaves[l].a, leaves[l].n);
    if (tr->a[i].op == OP_IF) {
      int a = i + 1, b = span(tr, a), d = span(tr, b);
      for (int c = 0; c < ncond; c++) try_edit(x, a, b, conds[c].a, conds[c].n);
      Node tmp[MAXN];
      memcpy(tmp, tr->a + b, (d - b) * sizeof(Node)); try_edit(x, i, j, tmp, d - b);
      memcpy(tmp, tr->a + d, (j - d) * sizeof(Node)); try_edit(x, i, j, tmp, j - d);
    }
  }
  for (int p = 0; p < np; p++) {
    int i = pos[p], j = span(tr, i), len = j - i;
    for (int c = 0; c < ncond; c++) for (int l = 0; l < nleaf; l++) for (int side = 0; side < 2; side++) {
      if (tr->n + conds[c].n + leaves[l].n + 1 > MAXN) continue;
      if (editno++ % nparts != part) continue;
      Node w[MAXN * 2]; int n = 0; w[n++] = (Node){OP_IF, 0};
      memcpy(w + n, conds[c].a, conds[c].n * sizeof(Node)); n += conds[c].n;
      if (!side) { memcpy(w + n, leaves[l].a, leaves[l].n * sizeof(Node)); n += leaves[l].n; }
      memcpy(w + n, tr->a + i, len * sizeof(Node)); n += len;
      if (side) { memcpy(w + n, leaves[l].a, leaves[l].n * sizeof(Node)); n += leaves[l].n; }
      Ind y = *x; if (splice(&y.t[T_P], i, j, w, n)) offer(&y);
    }
  }
}
int main(int argc, char **argv) {
  /* tree part nparts out in...   part -1: only rank the inputs */
  part = atoi(argv[1]); nparts = atoi(argv[2]); const char *out = argv[3];
  bufA = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  bufB = mmap(0, 1 << 16, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
  for (int i = 0; i < (1 << 17); i++) lg[i] = log2f(1.0f + i);
  img = malloc(1 << 22); make_states(); sizew = 0.002;
  for (int i = 0; i < NSTRIP; i++) { strips[i].W = 192; strips[i].H = 160; load_strip(&strips[i], "words", getenv("SHUFFLE") != 0); }
  load_list("runs/tree_cond.txt", conds, &ncond); load_list("runs/tree_leaf.txt", leaves, &nleaf); filter_leaves();
  if (part == 0) fprintf(stderr, "conditions %d leaves %d\n", ncond, nleaf);
  static char line[8192]; Ind c; int got = 0;
  for (int i = 4; i < argc; i++) {
    FILE *f = fopen(argv[i], "r"); if (!f) continue;
    while (fgets(line, sizeof line, f)) for (int t = 0; t < NTREE; t++) {
      size_t l = strlen(treename[t]);
      if (!strncmp(line, treename[t], l) && !strncmp(line + l, " = ", 3)) { c.t[t].n = 0; parse(line + l + 3, &c.t[t]); got |= 1 << t; if (got == 31) { offer(&c); got = 0; } }
    }
    fclose(f);
  }
  if (part >= 0) { if (nnext > 2) nnext = 2; memcpy(beam, nxt_, sizeof beam); nbeam = nnext; for (int b = 0; b < nbeam; b++) { editno = b * 7919; all_edits(&beam[b]); } }
  FILE *f = fopen(out, "w"); for (int i = 0; i < nnext; i++) print_ind(f, &nxt_[i]); fclose(f);
  if (nnext) { char buf[4096]; print_node(buf, &nxt_[0].t[T_P], 0); printf("score %.5f nodes %d  P = %s\n", nxt_[0].data, nxt_[0].t[T_P].n, buf); }
  return 0;
}
