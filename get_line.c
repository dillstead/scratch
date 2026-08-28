// gcc -Werror -Wall -Wextra -Wno-error=unused-parameter -Wno-error=unused-function -Wno-error=unused-variable -Wconversion -Wno-error=sign-conversion -fsanitize=undefined -fno-diagnostics-color -DTEST -O0 -g3 -o get_line get_line.c && echo "no error"
#include <stdlib.h>
#include <stddef.h>
#include <stdint.h>
#include <stdbool.h>
#include <unistd.h>

typedef uint8_t    u8;
typedef int32_t    b32;
typedef int32_t    i32;
typedef uint32_t   u32;
typedef int64_t    i64;
typedef uint64_t   u64;
typedef char       byte;
typedef ptrdiff_t  size;
typedef size_t     usize;
typedef intptr_t   iptr;

struct s8;

#define assert(c)     while (!(c)) *(volatile int *)0 = 0
#define sizeof(x)     (size) sizeof(x)
#define countof(a)    (size)(sizeof(a) / sizeof(*(a)))
#define lengthof(s)   (countof(s) - 1)
#define s8(s)         (struct s8){(u8 *)s, lengthof(s)}
#define s8nul         (struct s8){(u8 *)"", 1}
#define xset(d, c, n) __builtin_memset(d, c, n)
#define xcpy(d, s, n) __builtin_memcpy(d, s, n)
#define xcmp(d, s, n) __builtin_memcmp(d, s, n)

static usize to_usize(size v)
{
    assert(v >= 0);
    return (usize) v;
}

struct arena {
    u8 *beg;
    u8 *end;
};

static void oom(void)
{
    exit(1);
}
    
#define new(a, t, n) (t *) alloc(a, sizeof(t), _Alignof(t), n)
static void *alloc(struct arena *a, size sz, size align, size count)
{
    size pad = -(iptr) a->beg & (align - 1);
    size avail = a->end - a->beg - pad;
    if (avail < 0 || count > avail / sz) {
        oom();
    }
    
    u8 *p = a->beg + pad;
    a->beg += pad + count * sz;

    return xset(p, 0, (usize) (count * sz));
}

struct buf
{
    u8 *buf;
    size pos;
    size cap;
    size len;
    int fd;
    int eof;
    int err;
};

static void fill(struct buf *b)
{
    b->len = 0;
    b->pos = 0;
    while (!b->eof && !b->err && b->len < b->cap) {
        size amt = b->cap - b->len;
        size br = read(b->fd, b->buf + b->len, to_usize(amt));
        
        if (br > 0) {
            b->len += br;
        } else {
            b->err = br < 0;
            b->eof = br == 0;
        }
    }
}

static size input(struct buf *b, u8 *dst, size len)
{
    size tot = 0;
    u8 *end = dst + len;
    while (dst < end) {
        if (b->pos == b->len) {
            fill(b);
            if (!b->len) {
                break;
            }
        }

        size left = end - dst;
        size avail = b->len - b->pos;
        size amt = avail < left ? avail : left;

        for (size i = 0; i < amt; i++) {
            dst[i] = b->buf[b->pos + i];
        }
        b->pos += amt;
        dst += amt;
        tot += amt;
    }
    return tot;
}

static void flush(struct buf *b)
{
    b->err |= b->fd < 0;
    if (!b->err && b->len) {
        b->err |= write(b->fd, b->buf, to_usize(b->len)) < b->len;
        b->len = 0;
    }
}

static void append(struct buf *b, u8 *src, size len)
{
    u8 *end = src + len;
    while (!b->err && src < end) {
        size left = end - src;
        size avail = b->cap - b->len;
        size amt = avail < left ? avail : left;

        for (size i = 0; i < amt; i++) {
            b->buf[b->len + i] = src[i];
        }
        b->len += amt;
        src += amt;

        if (amt < left) {
            flush(b);
        }
    }
}

#define append_s8(b, s)   append(b, s.data, s.len)

struct s8
{
    u8 *data;
    size len;
};

static size get_line(struct arena *a, struct buf *buf, u8 **linep, size *cap)
{
    size cnt = 0;
    u8 c = 0;

    while (c != '\n' && input(buf, &c, 1) > 0) {
        if (cnt == *cap) {
            *cap *= 2;
            u8 *line = new(a, u8, *cap);
            xcpy(line, *linep, to_usize(cnt));
            *linep = line;
        }
        (*linep)[cnt++] = c;
    }
    return !buf->err ? cnt : -1;
}

static u8 mem[1 << 20];

int main(void)
{
    struct arena a = { mem, mem + sizeof mem };
    struct buf out = { (u8[1 << 8]) { 0 }, 0, 1 << 8, 0, 1, 0, 0 };
    struct buf in = { (u8[1 << 8]) { 0 }, 0, 1 << 8, 0, 0, 0, 0 };
    size cap = 1 << 2;
    size cnt;
    u8 *line = new(&a, u8, cap);

    while ((cnt = get_line(&a, &in, &line, &cap)) > 0) {
        append(&out, line, cnt);
    }
    flush(&out);
    
    return EXIT_SUCCESS;
}
