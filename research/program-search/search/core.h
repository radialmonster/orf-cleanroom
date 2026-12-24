/* core.h : expression trees, x86-64 compiler, data loading and scoring shared by the search stages. See SEARCH_SPACE.md. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <sys/mman.h>

enum { OP_CONST, OP_VAR, OP_ABS, OP_ADD, OP_SUB, OP_MUL, OP_SHL, OP_SHR, OP_AND, OP_OR, OP_XOR,
       OP_LT, OP_GT, OP_EQ, OP_MIN, OP_MAX, OP_IF, NOPS };
static const char *opname[NOPS] = {"c","v","abs","add","sub","mul","shl","shr","and","or","xor","lt","gt","eq","min","max","if"};
static const int arity[NOPS] = {0,0,1,2,2,2,2,2,2,2,2,2,2,2,2,2,3};

enum { V_h, V_m, V_long, V_c0, V_c1, V_P, V_R, V_V, V_W, V_N, V_NW, V_NE, V_WW, V_NN, V_X1, V_Y1, V_XY,
       V_hasW, V_hasN, NVARS };
static const char *varname[NVARS] = {"h","m","long","c0","c1","P","R","V","W","N","NW","NE","WW","NN","X1","Y1","XY","hasW","hasN"};
#define FIRSTNB V_W
#define NNB 9

enum { T_P, T_R, T_V, T_C0, T_C1, NTREE };
static const char *treename[NTREE] = {"P","R","V","C0","C1"};

#define MAXN 64
static int rowmode = 0;   /* stage 3: rows 0 and 1 only; P and V frozen */
typedef struct { uint8_t op; int32_t val; } Node;
typedef struct { int n; Node a[MAXN]; } Tree;
typedef struct { Tree t[NTREE]; double fit, data; } Ind;

/* ---------- random ---------- */
static uint64_t rs;
static uint32_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (uint32_t)(rs >> 16); }
static int ri(int n) { return (int)(rnd() % (uint32_t)n); }

static int span(const Tree *t, int i) {   /* index just past the subtree at i */
  int need = 1;
  while (need) { need += arity[t->a[i].op] - 1; i++; }
  return i;
}
static int splice(Tree *t, int i, int j, const Node *src, int len) {  /* replace [i,j) by src */
  int nn = t->n - (j - i) + len;
  if (nn > MAXN) return 0;
  Node tmp[MAXN * 2];
  memcpy(tmp, src, len * sizeof(Node));
  Node tail[MAXN]; int tl = t->n - j;
  memcpy(tail, t->a + j, tl * sizeof(Node));
  memcpy(t->a + i, tmp, len * sizeof(Node));
  memcpy(t->a + i + len, tail, tl * sizeof(Node));
  t->n = nn;
  return 1;
}

/* ---------- x86-64 compiler: expression result in eax, variables at [rdi+4*k] ---------- */
static uint8_t *code; static int cp;
static void e1(int a) { code[cp++] = a; }
static void e4(int32_t v) { memcpy(code + cp, &v, 4); cp += 4; }
static void load_eax(const Node *n) { if (n->op == OP_CONST) { e1(0xB8); e4(n->val); } else { e1(0x8B); e1(0x87); e4(4 * n->val); } }
static void load_ecx(const Node *n) { if (n->op == OP_CONST) { e1(0xB9); e4(n->val); } else { e1(0x8B); e1(0x8F); e4(4 * n->val); } }
static void comp(const Tree *t, int i) {
  const Node *n = &t->a[i];
  if (arity[n->op] == 0) { load_eax(n); return; }
  if (n->op == OP_ABS) { comp(t, i + 1); e1(0x89); e1(0xC1); e1(0xF7); e1(0xD9); e1(0x0F); e1(0x48); e1(0xC8); e1(0x89); e1(0xC8);
    /* mov ecx,eax; neg ecx; cmovs ecx,eax; mov eax,ecx */ return; }
  int a = i + 1, b = span(t, a);
  if (n->op == OP_IF) {
    int d = span(t, b);
    comp(t, a);
    e1(0x85); e1(0xC0); e1(0x0F); e1(0x84); int j1 = cp; e4(0);
    comp(t, b);
    e1(0xE9); int j2 = cp; e4(0);
    int32_t off = cp - (j1 + 4); memcpy(code + j1, &off, 4);
    comp(t, d);
    off = cp - (j2 + 4); memcpy(code + j2, &off, 4);
    return;
  }
  if (arity[t->a[b].op] == 0) { comp(t, a); load_ecx(&t->a[b]); }
  else { comp(t, a); e1(0x50); comp(t, b); e1(0x89); e1(0xC1); e1(0x58); }  /* push; mov ecx,eax; pop */
  switch (n->op) {
    case OP_ADD: e1(0x01); e1(0xC8); break;
    case OP_SUB: e1(0x29); e1(0xC8); break;
    case OP_MUL: e1(0x0F); e1(0xAF); e1(0xC1); break;
    case OP_SHL: e1(0xD3); e1(0xE0); break;
    case OP_SHR: e1(0xD3); e1(0xF8); break;
    case OP_AND: e1(0x21); e1(0xC8); break;
    case OP_OR:  e1(0x09); e1(0xC8); break;
    case OP_XOR: e1(0x31); e1(0xC8); break;
    case OP_LT: case OP_GT: case OP_EQ:
      e1(0x39); e1(0xC8); e1(0x0F); e1(n->op == OP_LT ? 0x9C : n->op == OP_GT ? 0x9F : 0x94); e1(0xC0);
      e1(0x0F); e1(0xB6); e1(0xC0); break;
    case OP_MIN: e1(0x39); e1(0xC8); e1(0x0F); e1(0x4F); e1(0xC1); break;  /* cmovg eax,ecx */
    case OP_MAX: e1(0x39); e1(0xC8); e1(0x0F); e1(0x4C); e1(0xC1); break;  /* cmovl eax,ecx */
  }
}
typedef void (*Fn)(int32_t *);
static void store(int var) { e1(0x89); e1(0x87); e4(4 * var); }
#define TMP0 NVARS
#define TMP1 (NVARS+1)
static uint8_t *bufA, *bufB;
static Fn build(const Ind *c) {   /* one function: P, R, V, then both carried values */
  code = bufA; cp = 0;
  comp(&c->t[T_P], 0); store(V_P);
  comp(&c->t[T_R], 0); store(V_R);
  comp(&c->t[T_V], 0);
  e1(0x3D); e4(-65536); e1(0x7D); e1(0x05); e1(0xB8); e4(-65536);   /* clamp low  */
  e1(0x3D); e4(131071); e1(0x7E); e1(0x05); e1(0xB8); e4(131071);   /* clamp high */
  store(V_V);
  comp(&c->t[T_C0], 0); store(TMP0);
  comp(&c->t[T_C1], 0); store(TMP1);
  e1(0x8B); e1(0x87); e4(4 * TMP0); store(V_c0);
  e1(0x8B); e1(0x87); e4(4 * TMP1); store(V_c1);
  e1(0xC3);
  return (Fn)bufA;
}
static Fn build_value(const Ind *c) {   /* P, R, V only (for the constraint tests) */
  code = bufB; cp = 0;
  comp(&c->t[T_P], 0); store(V_P);
  comp(&c->t[T_R], 0); store(V_R);
  comp(&c->t[T_V], 0); store(V_V);
  e1(0xC3);
  return (Fn)bufB;
}

/* ---------- data ---------- */
typedef struct { const char *name; int dark; double weight; int W, H; uint32_t *w; } Strip;
#define NSTRIP 5
#define MAXSTRIP 12
static Strip strips[MAXSTRIP] = {
  {"P1010009", 1, 1.0, 256, 256, 0}, {"P1010011", 1, 1.0, 256, 256, 0},
  {"P1010015", 0, 0.5, 256, 256, 0}, {"P1010014", 0, 0.5, 256, 256, 0}, {"1993", 0, 0.5, 256, 256, 0}};

static void load_strip(Strip *s, const char *dir, int shuffle) {
  char path[512]; snprintf(path, sizeof path, "%s/%s.w", dir, s->name);
  FILE *f = fopen(path, "rb"); if (!f) { perror(path); exit(1); }
  uint32_t hdr[2]; if (fread(hdr, 4, 2, f) != 2) exit(1);
  int FW = hdr[0], FH = hdr[1];
  if (!s->W) s->W = FW;
  uint32_t *all = malloc((size_t)FW * FH * 4);
  if (fread(all, 4, (size_t)FW * FH, f) != (size_t)FW * FH) exit(1);
  fclose(f);
  if (shuffle) {                       /* control: permute the words of the whole file */
    uint64_t save = rs; rs = 0x9E3779B97F4A7C15ULL;
    for (size_t i = (size_t)FW * FH - 1; i > 0; i--) {
      size_t j = (size_t)((((uint64_t)rnd() << 32) | rnd()) % (i + 1));
      uint32_t t = all[i]; all[i] = all[j]; all[j] = t;
    }
    rs = save;
  }
  s->w = malloc((size_t)s->W * s->H * 4);
  for (int y = 0; y < s->H; y++) memcpy(s->w + (size_t)y * s->W, all + (size_t)y * FW, s->W * 4);
  free(all);
}

/* no wasted words, measured in states that really occur: at sampled pixels try 64 different (h,m) */
#define SAMPLE_STEP 509
static long dup_count, dup_tried, eqv_bad, eqv_tried;
static void probe_words(Fn val, const int32_t *state, int interior, int real_m, int which) {
  int32_t out[64];
  int base_m = real_m > 4 ? real_m - 4 : 0;
  for (int k = 0; k < 64; k++) {
    int32_t a[NVARS + 2]; memcpy(a, state, sizeof(int32_t) * NVARS);
    static const int off[8] = {0,1,2,3,8,32,128,512};
    a[V_h] = k & 7; a[V_m] = rowmode ? base_m + off[k >> 3] : base_m + (k >> 3); val(a); out[k] = a[V_V];
    for (int j = 0; j < k; j++) if (out[j] == out[k]) { dup_count++; break; }
    /* follows its neighbours, in this real state: shift all neighbours, V must shift equally */
    if (interior && (k & 3) == (which & 3)) {
      int32_t b[NVARS + 2]; memcpy(b, a, sizeof(int32_t) * NVARS);
      int K = 4 * (1 + 2 * (which % 37));
      b[V_h] = k & 7; b[V_m] = base_m + (k >> 3);
      for (int n = 0; n < NNB; n++) b[FIRSTNB + n] += K;
      val(b); eqv_tried++;
      if (b[V_V] != out[k] + K) eqv_bad++;
    }
  }
  dup_tried += 64;
}
static void run_strip(Fn fn, Fn val, const Strip *s, int32_t *img) {
  int W = s->W, H = s->H;
  int32_t v[NVARS + 2];
  for (int y = 0; y < H; y++) {
    int32_t lane[2][2] = {{0,0},{0,0}};
    const uint32_t *wp = s->w + (size_t)y * W;
    int32_t *row = img + (size_t)y * W;
    const int32_t *r1 = y >= 1 ? row - W : 0, *r2 = y >= 2 ? row - 2 * W : 0, *r4 = y >= 4 ? row - 4 * W : 0;
    for (int x = 0; x < W; x++) {
      uint32_t w = wp[x]; int l = x & 1;
      v[V_h] = (w >> 24) & 7; v[V_m] = w & 0xffffff; v[V_long] = (w >> 27) & 1;
      v[V_c0] = lane[l][0]; v[V_c1] = lane[l][1];
      v[V_W] = x >= 2 ? row[x-2] : 0;
      v[V_N] = r2 ? r2[x] : 0;
      v[V_NW] = r2 && x >= 2 ? r2[x-2] : 0;
      v[V_NE] = r2 && x + 2 < W ? r2[x+2] : 0;
      v[V_WW] = x >= 4 ? row[x-4] : 0;
      v[V_NN] = r4 ? r4[x] : 0;
      v[V_X1] = x >= 1 ? row[x-1] : 0;
      v[V_Y1] = r1 ? r1[x] : 0;
      v[V_XY] = r1 && x >= 1 ? r1[x-1] : 0;
      v[V_hasW] = x >= 2; v[V_hasN] = y >= 2;
      if (((size_t)y * W + x) % SAMPLE_STEP == 0) probe_words(val, v, x >= 4 && y >= 4 && x + 2 < W, v[V_m], (int)(((size_t)y * W + x) / SAMPLE_STEP));
      fn(v);
      row[x] = v[V_V]; lane[l][0] = v[V_c0]; lane[l][1] = v[V_c1];
    }
  }
}

static float lg[1 << 17];
static inline double bits(int d) { if (d < 0) d = -d; if (d > 65535) d = 65535; return lg[d]; }
static double score_strip(const Strip *s, const int32_t *img) {
  int W = s->W, H = s->H, M = 8; double sum = 0; long n = 0;
  if (s->dark) {
    static int hist[65536]; memset(hist, 0, sizeof hist);
    long tot = 0;
    for (int y = M; y < H; y++) for (int x = M; x < W; x++) { int v = img[y*W+x]; if (v >= 0 && v < 65536) { hist[v]++; tot++; } }
    int med = 0; long acc = 0; while (med < 65535 && (acc += hist[med]) * 2 < tot) med++;
    for (int y = M; y < H; y++) for (int x = M; x < W; x++, n++) {
      int v = img[y*W+x]; sum += v < 0 || v > 65535 ? 16.0 : bits(v - med);
    }
  } else {
    for (int y = M; y < H; y++) for (int x = M; x < W; x++, n++) {
      int v = img[y*W+x];
      sum += v < 0 || v > 65535 ? 16.0 : 0.5 * (bits(v - img[y*W+x-2]) + bits(v - img[(y-2)*W+x]));
    }
  }
  return sum / n;
}

/* ---------- hard constraints ---------- */
#define NST 48
static int32_t states[NST][NVARS]; static int shift[NST];
static void make_states(void) {
  uint64_t save = rs; rs = 12345;
  for (int i = 0; i < NST; i++) {
    int32_t *v = states[i]; int base = 500 + ri(2000), sp = 1 << (1 + ri(9));
    memset(v, 0, sizeof states[i]);
    for (int k = 0; k < NNB; k++) v[FIRSTNB + k] = base + ri(sp);
    v[V_h] = ri(8); v[V_m] = ri(4) ? ri(8) : ri(200); v[V_long] = 0;
    v[V_c0] = ri(9) - 4; v[V_c1] = ri(9) - 4; v[V_hasW] = 1; v[V_hasN] = 1;
    shift[i] = 4 * (1 + 2 * ri(600));   /* arbitrary multiple of 4, not a power of two */
    if (i < 4) v[V_c0] = v[V_c1] = 0;   /* every row starts with zero carried values */
    if (i < 2) { for (int k = 0; k < NNB; k++) v[FIRSTNB + k] = 0; v[V_hasW] = v[V_hasN] = 0; } /* very first pixel */
  }
  rs = save;
}
/* rows 0 and 1: dark frames must stay flat; in scene frames the two same-colour lanes must agree */
static double score_rows(const Strip *s, const int32_t *img) {
  int W = s->W; double sum = 0; long n = 0;
  if (s->dark) {
    for (int y = 0; y < 2; y++) for (int l = 0; l < 2; l++) for (int b0 = 8 + l; b0 + 512 <= W; b0 += 512) {
      const int32_t *r = img + y * W + b0;
      long mean = 0; for (int i = 0; i < 256; i++) mean += r[2*i]; mean /= 256;
      int hh[129] = {0};
      for (int i = 0; i < 256; i++) { long d = r[2*i] - mean; if (d < -64) d = -64; if (d > 64) d = 64; hh[d + 64]++; }
      int k = 0, a = 0; while ((a += hh[k]) * 2 < 256) k++;
      int bm = mean + k - 64;
      for (int i = 0; i < 256; i++, n++) { int v = r[2*i]; sum += v < 0 || v > 65535 ? 16.0 : bits(v - bm); }
    }
    return sum / n;
  }
  double a = 0, b = 0, out = 0;
  for (int x = 0; x + 1 < W; x += 2) {
    a += bits(img[x + 1] - img[W + x]); b += bits(img[x] - img[W + x + 1]); n++;
  }
  for (int i = 0; i < 2 * W; i++) if (img[i] < 0 || img[i] > 65535) out += 16.0;
  return (a < b ? a : b) / n + out / (2 * W);
}
static double constraints(const Ind *c) {
  Fn f = build_value(c);
  int bad = 0;
  for (int i = 4; i < NST; i++) {
    int32_t a[NVARS], b[NVARS];
    memcpy(a, states[i], sizeof a); memcpy(b, states[i], sizeof b);
    for (int k = 0; k < NNB; k++) b[FIRSTNB + k] += shift[i];
    f(a); f(b);
    if ((int64_t)b[V_V] - a[V_V] != shift[i]) bad++;
  }
  double pen = 0;
  if (bad) pen += 20.0 + 20.0 * bad / (NST - 4);
  return pen;
}

static int32_t *img;
static double sizew = 0.01;   /* score per node */
static int nstrip = NSTRIP;   /* stage 1 uses only the two dark strips */

static int nodes(const Ind *c) { int n = 0; for (int i = 0; i < NTREE; i++) n += c->t[i].n; return n; }
/* cutoff: stop early once the candidate cannot beat it */
static void evaluate(Ind *c, double cutoff) {
  double pen = constraints(c), size = sizew * nodes(c);
  if (pen > 0) { c->data = 99; c->fit = 40 + pen + size; return; }
  Fn val = build_value(c);
  Fn f = build(c);
  double sum = 0; dup_count = dup_tried = eqv_bad = eqv_tried = 0;
  for (int i = 0; i < nstrip; i++) {
    long d0 = dup_count, t0 = dup_tried, b0 = eqv_bad, u0 = eqv_tried;
    run_strip(f, val, &strips[i], img);
    sum += strips[i].weight * (rowmode ? score_rows(&strips[i], img) : score_strip(&strips[i], img));
    if (dup_count > d0) sum += 2.0 + 10.0 * (double)(dup_count - d0) / (dup_tried - t0);
    if (eqv_bad > b0) sum += 2.0 + 10.0 * (double)(eqv_bad - b0) / (eqv_tried - u0);
    if (sum + size > cutoff) { c->data = 99; c->fit = sum + size + 0.5; return; }
  }
  c->data = sum; c->fit = sum + size;
}

/* ---------- text form ---------- */
static int print_node(char *o, const Tree *t, int i) {
  const Node *n = &t->a[i]; int len = 0;
  if (n->op == OP_CONST) return sprintf(o, "%d", n->val);
  if (n->op == OP_VAR) return sprintf(o, "%s", varname[n->val]);
  len += sprintf(o + len, "%s(", opname[n->op]);
  int ch = i + 1;
  for (int a = 0; a < arity[n->op]; a++) {
    if (a) o[len++] = ',';
    len += print_node(o + len, t, ch); ch = span(t, ch);
  }
  o[len++] = ')'; o[len] = 0;
  return len;
}
static const char *parse(const char *s, Tree *t) {
  while (*s == ' ') s++;
  Node *n = &t->a[t->n++];
  if ((*s >= '0' && *s <= '9') || *s == '-') { char *e; n->op = OP_CONST; n->val = strtol(s, &e, 10); return e; }
  char id[8]; int k = 0;
  while (((*s|32) >= 'a' && (*s|32) <= 'z') || (*s >= '0' && *s <= '9')) id[k++] = *s++;
  id[k] = 0;
  if (*s == '(') {
    for (int o = OP_ABS; o < NOPS; o++) if (!strcmp(id, opname[o])) {
      n->op = o; n->val = 0; s++;
      for (int a = 0; a < arity[o]; a++) { s = parse(s, t); if (*s == ',' || *s == ')') s++; }
      return s;
    }
  } else for (int v = 0; v < NVARS; v++) if (!strcmp(id, varname[v])) { n->op = OP_VAR; n->val = v; return s; }
  fprintf(stderr, "parse error at %s\n", id); exit(1);
}
static void print_ind(FILE *f, const Ind *c) {
  char buf[4096];
  fprintf(f, "# fit %.5f data %.5f nodes %d\n", c->fit, c->data, nodes(c));
  for (int i = 0; i < NTREE; i++) { print_node(buf, &c->t[i], 0); fprintf(f, "%s = %s\n", treename[i], buf); }
}
