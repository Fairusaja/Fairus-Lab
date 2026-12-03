"""Langkah penyelesaian matematika (fungsi murni, tanpa Streamlit, mudah diuji).

Semua fungsi mengembalikan daftar baris Markdown. Rumus memakai LaTeX di antara tanda $...$
sehingga bisa ditampilkan langsung dengan st.markdown.
"""
import ast
import math


# ---------- format angka ----------
def _n(x, d=6):
    """Angka untuk dalam rumus: bulat tanpa .0, desimal dipangkas."""
    x = float(x)
    if x.is_integer() and abs(x) < 1e15:
        return str(int(x))
    s = f"{x:.{d}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _p(x):
    """Angka dengan kurung bila negatif, untuk substitusi ke rumus."""
    s = _n(x)
    return f"({s})" if s.startswith("-") else s


# ---------- faktorisasi ----------
def factorize(n):
    """{prima: pangkat}. factorize(360) = {2: 3, 3: 2, 5: 1}."""
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def _ftex(f):
    if not f:
        return "1"
    return r" \times ".join(f"{p}^{{{k}}}" if k > 1 else str(p) for p, k in sorted(f.items()))


# ---------- persamaan linear ----------
def linear_steps(a, b, c):
    if a == 0:
        raise ValueError("Nilai a tidak boleh nol.")
    x = (c - b) / a
    return [
        f"**1. Bentuk persamaan:** ${_n(a)}x + {_p(b)} = {_n(c)}$",
        f"**2. Pindahkan konstanta ke kanan:** ${_n(a)}x = {_n(c)} - {_p(b)} = {_n(c - b)}$",
        f"**3. Bagi kedua ruas dengan {_n(a)}:** $x = \\frac{{{_n(c - b)}}}{{{_n(a)}}} = {_n(x)}$",
        f"**4. Periksa:** ${_n(a)} \\times {_p(x)} + {_p(b)} = {_n(a * x + b)}$ ✓",
    ]


# ---------- persamaan kuadrat ----------
def quadratic_steps(a, b, c):
    """Langkah penyelesaian ax² + bx + c = 0. Mengembalikan (baris langkah, daftar akar)."""
    if a == 0:
        raise ValueError("Koefisien a tidak boleh nol.")
    d = b * b - 4 * a * c
    out = [
        "**1. Kenali koefisien** dari bentuk $ax^2 + bx + c = 0$:",
        f"$a = {_n(a)},\\quad b = {_n(b)},\\quad c = {_n(c)}$",
        "**2. Hitung diskriminan** $D = b^2 - 4ac$:",
        f"$D = {_p(b)}^2 - 4({_n(a)})({_p(c)}) = {_n(b * b)} - {_n(4 * a * c)} = {_n(d)}$",
    ]
    roots = []
    if d > 0:
        s = math.sqrt(d)
        x1, x2 = (-b + s) / (2 * a), (-b - s) / (2 * a)
        roots = [x1, x2]
        out += [
            "**3. Karena** $D > 0$, **ada dua akar real berbeda.** Pakai rumus abc:",
            f"$x_{{1,2}} = \\frac{{-b \\pm \\sqrt{{D}}}}{{2a}} = \\frac{{-({_n(b)}) \\pm \\sqrt{{{_n(d)}}}}}{{2({_n(a)})}}$",
            f"$x_1 = \\frac{{{_n(-b)} + {_n(s)}}}{{{_n(2 * a)}}} = {_n(x1)}$",
            f"$x_2 = \\frac{{{_n(-b)} - {_n(s)}}}{{{_n(2 * a)}}} = {_n(x2)}$",
        ]
    elif d == 0:
        x1 = -b / (2 * a)
        roots = [x1]
        out += [
            "**3. Karena** $D = 0$, **akarnya kembar.**",
            f"$x = \\frac{{-b}}{{2a}} = \\frac{{{_n(-b)}}}{{{_n(2 * a)}}} = {_n(x1)}$",
        ]
    else:
        re_, im = -b / (2 * a), math.sqrt(-d) / (2 * abs(a))
        out += [
            "**3. Karena** $D < 0$, **tidak ada akar real**, akarnya bilangan kompleks:",
            f"$x_{{1,2}} = \\frac{{-b}}{{2a}} \\pm \\frac{{\\sqrt{{-D}}}}{{2a}}i = {_n(re_)} \\pm {_n(im)}i$",
        ]
    if len(roots) == 2:
        out += [
            "**4. Periksa dengan rumus jumlah dan hasil kali akar:**",
            f"$x_1 + x_2 = -\\frac{{b}}{{a}} = {_n(-b / a)}$ (hitungan: ${_n(roots[0] + roots[1])}$) ✓",
            f"$x_1 \\cdot x_2 = \\frac{{c}}{{a}} = {_n(c / a)}$ (hitungan: ${_n(roots[0] * roots[1])}$) ✓",
            f"**5. Bentuk faktor:** ${_n(a)}(x - {_p(roots[0])})(x - {_p(roots[1])}) = 0$",
        ]
    return out, roots


# ---------- FPB dan KPK ----------
_JOIN = r" \times "

def gcd_lcm_steps(nums):
    """Langkah FPB dan KPK untuk dua atau lebih bilangan bulat positif. Mengembalikan (baris, fpb, kpk)."""
    nums = [int(v) for v in nums]
    if len(nums) < 2 or any(v <= 0 for v in nums):
        raise ValueError("Isi minimal dua bilangan bulat positif.")
    facs = [factorize(n) for n in nums]
    out = ["**1. Uraikan tiap bilangan menjadi faktor prima:**"]
    out += [f"- ${n} = {_ftex(f)}$" for n, f in zip(nums, facs)]

    primes = sorted(set().union(*[set(f) for f in facs]))
    common = [p for p in primes if all(p in f for f in facs)]
    fpb = 1
    parts = []
    for p in common:
        k = min(f[p] for f in facs)
        fpb *= p ** k
        parts.append(f"{p}^{{{k}}}" if k > 1 else str(p))
    out.append("**2. FPB**: ambil faktor prima yang ada di semua bilangan, dengan pangkat terkecil.")
    out.append(f"$\\text{{FPB}} = {_JOIN.join(parts) if parts else '1'} = {fpb}$")

    kpk = 1
    parts = []
    for p in primes:
        k = max(f.get(p, 0) for f in facs)
        kpk *= p ** k
        parts.append(f"{p}^{{{k}}}" if k > 1 else str(p))
    out.append("**3. KPK**: ambil semua faktor prima, dengan pangkat terbesar.")
    out.append(f"$\\text{{KPK}} = {_JOIN.join(parts) if parts else '1'} = {kpk}$")

    if len(nums) == 2:
        a, b = max(nums), min(nums)
        out.append("**4. Cara lain untuk FPB (algoritma Euclid):** bagi terus sampai sisanya 0.")
        while b:
            q, r = divmod(a, b)
            out.append(f"- ${a} = {q} \\times {b} + {r}$")
            a, b = b, r
        out.append(f"FPB adalah sisa terakhir yang bukan nol, yaitu ${a}$.")
        out.append(f"**5. Periksa:** $\\text{{FPB}} \\times \\text{{KPK}} = {fpb} \\times {kpk} = {fpb * kpk}$ "
                   f"dan ${nums[0]} \\times {nums[1]} = {nums[0] * nums[1]}$ ✓")
    return out, fpb, kpk


# ---------- turunan simbolik ----------
_FUN = {"sin", "cos", "tan", "exp", "ln", "log", "sqrt"}


def _prep(expr):
    return (expr.replace("^", "**").replace("×", "*").replace("÷", "/").replace("−", "-")
                .replace("√", "sqrt").replace("π", "pi").strip())


def _num(v):
    if isinstance(v, float) and v.is_integer() and abs(v) < 1e15:
        v = int(v)
    return ("n", v)


def _conv(n):
    if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
        return _num(n.value)
    if isinstance(n, ast.Name):
        if n.id == "x":
            return ("x",)
        if n.id in ("pi", "e"):
            return ("s", n.id)
        raise ValueError(f"'{n.id}' tidak dikenal. Variabel yang boleh: x.")
    if isinstance(n, ast.UnaryOp):
        if isinstance(n.op, ast.USub):
            return ("neg", _conv(n.operand))
        if isinstance(n.op, ast.UAdd):
            return _conv(n.operand)
    if isinstance(n, ast.BinOp):
        ops = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.Pow: "^"}
        if type(n.op) in ops:
            return (ops[type(n.op)], _conv(n.left), _conv(n.right))
    if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in _FUN
            and len(n.args) == 1 and not n.keywords):
        return ("f", n.func.id, _conv(n.args[0]))
    raise ValueError("Bentuk ini belum didukung untuk langkah simbolik.")


def parse(expr):
    return _conv(ast.parse(_prep(expr), mode="eval").body)


def has_x(n):
    return n[0] == "x" or (n[0] in ("+", "-", "*", "/", "^") and (has_x(n[1]) or has_x(n[2]))) \
        or (n[0] == "neg" and has_x(n[1])) or (n[0] == "f" and has_x(n[2]))


def _isn(n, v=None):
    return n[0] == "n" and (v is None or n[1] == v)


def _simp1(n):
    t = n[0]
    if t in ("n", "x", "s"):
        return n
    if t == "neg":
        a = _simp1(n[1])
        if _isn(a):
            return _num(-a[1])
        return a[1] if a[0] == "neg" else ("neg", a)
    if t == "f":
        return ("f", n[1], _simp1(n[2]))
    a, b = _simp1(n[1]), _simp1(n[2])
    if t == "+":
        if _isn(a, 0):
            return b
        if _isn(b, 0):
            return a
        if _isn(a) and _isn(b):
            return _num(a[1] + b[1])
        if a == b:
            return ("*", ("n", 2), a)
        if b[0] == "neg":
            return ("-", a, b[1])
        if _isn(b) and b[1] < 0:
            return ("-", a, _num(-b[1]))
        return ("+", a, b)
    if t == "-":
        if _isn(b, 0):
            return a
        if _isn(a, 0):
            return _simp1(("neg", b))
        if _isn(a) and _isn(b):
            return _num(a[1] - b[1])
        if a == b:
            return ("n", 0)
        if b[0] == "neg":
            return ("+", a, b[1])
        return ("-", a, b)
    if t == "*":
        if _isn(a, 0) or _isn(b, 0):
            return ("n", 0)
        if _isn(a, 1):
            return b
        if _isn(b, 1):
            return a
        if _isn(a, -1):
            return ("neg", b)
        if _isn(b, -1):
            return ("neg", a)
        if _isn(a) and _isn(b):
            return _num(a[1] * b[1])
        if _isn(b) and not _isn(a):
            return ("*", b, a)
        if a[0] == "neg":
            return _simp1(("neg", ("*", a[1], b)))
        if b[0] == "neg":
            return _simp1(("neg", ("*", a, b[1])))
        if _isn(a) and b[0] == "*" and _isn(b[1]):
            return ("*", _num(a[1] * b[1][1]), b[2])
        if a == b:
            return ("^", a, ("n", 2))
        return ("*", a, b)
    if t == "/":
        if _isn(a, 0):
            return ("n", 0)
        if _isn(b, 1):
            return a
        if _isn(a) and _isn(b) and b[1] != 0 and float(a[1] / b[1]).is_integer():
            return _num(a[1] / b[1])
        if a == b:
            return ("n", 1)
        return ("/", a, b)
    if t == "^":
        if _isn(b, 0):
            return ("n", 1)
        if _isn(b, 1):
            return a
        if _isn(a, 1):
            return ("n", 1)
        if _isn(a) and _isn(b) and isinstance(a[1], int) and isinstance(b[1], int) and 0 <= b[1] <= 16:
            return _num(a[1] ** b[1])
        return ("^", a, b)
    return n


def simp(n):
    for _ in range(10):
        m = _simp1(n)
        if m == n:
            return m
        n = m
    return n


_PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "neg": 2, "^": 4}


def _prec(n):
    if n[0] == "n":
        return 9 if n[1] >= 0 else 1
    return _PREC.get(n[0], 9)


def _fn(v):
    if isinstance(v, float) and not v.is_integer():
        return f"{v:.6g}"
    return str(int(v))


def fmt(n, tex=True):
    """Ubah pohon ekspresi menjadi LaTeX (tex=True) atau teks biasa."""
    t = n[0]

    def wrap(child, need):
        s = fmt(child, tex)
        if need:
            return f"\\left({s}\\right)" if tex else f"({s})"
        return s

    if t == "n":
        return _fn(n[1])
    if t == "x":
        return "x"
    if t == "s":
        return ("\\pi" if n[1] == "pi" else "e") if tex else ("π" if n[1] == "pi" else "e")
    if t == "neg":
        return "-" + wrap(n[1], _prec(n[1]) < 2)
    if t == "+":
        return wrap(n[1], _prec(n[1]) < 1) + " + " + wrap(n[2], _prec(n[2]) < 1)
    if t == "-":
        return wrap(n[1], _prec(n[1]) < 1) + " - " + wrap(n[2], _prec(n[2]) <= 1)
    if t == "*":
        a, b = n[1], n[2]
        left = wrap(a, _prec(a) < 2)
        right = wrap(b, _prec(b) < 2 or (not tex and b[0] == "/"))
        if tex and _isn(a) and a[1] > 0 and b[0] in ("x", "s", "f", "^") and not (b[0] == "^" and _isn(b[1])):
            return left + right
        return left + (" \\cdot " if tex else "·") + right
    if t == "/":
        if tex:
            return f"\\frac{{{fmt(n[1], True)}}}{{{fmt(n[2], True)}}}"
        return wrap(n[1], _prec(n[1]) < 2) + " / " + wrap(n[2], _prec(n[2]) <= 2)
    if t == "^":
        a, e = n[1], n[2]
        base = wrap(a, a[0] not in ("x", "s") and not (a[0] == "n" and a[1] >= 0))
        if tex:
            return f"{base}^{{{fmt(e, True)}}}"
        return base + "^" + wrap(e, e[0] not in ("x", "s", "n") or (e[0] == "n" and e[1] < 0))
    if t == "f":
        name, u = n[1], n[2]
        if tex:
            if name == "sqrt":
                return f"\\sqrt{{{fmt(u, True)}}}"
            if name == "exp":
                return f"e^{{{fmt(u, True)}}}"
            if name == "log":
                return f"\\log_{{10}}\\left({fmt(u, True)}\\right)"
            return f"\\{name}\\left({fmt(u, True)}\\right)"
        if name == "exp":
            return f"e^({fmt(u, False)})"
        return f"{name}({fmt(u, False)})"
    return "?"


def evaluate(n, x):
    """Hitung nilai pohon ekspresi di titik x."""
    t = n[0]
    if t == "n":
        return n[1]
    if t == "x":
        return x
    if t == "s":
        return math.pi if n[1] == "pi" else math.e
    if t == "neg":
        return -evaluate(n[1], x)
    if t == "f":
        v = evaluate(n[2], x)
        return {"sin": math.sin, "cos": math.cos, "tan": math.tan, "exp": math.exp, "ln": math.log,
                "log": math.log10, "sqrt": math.sqrt}[n[1]](v)
    a, b = evaluate(n[1], x), evaluate(n[2], x)
    return {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / b,
            "^": lambda: a ** b}[t]()


def _d(n, log, depth):
    """Turunan mentah terhadap x; mencatat tiap aturan yang dipakai ke `log`."""
    t = n[0]
    if t in ("n", "s"):
        return ("n", 0)
    if t == "x":
        return ("n", 1)

    def note(rule, res, always=True):
        if always:
            log.append((rule, n, res))
        return res

    if t == "neg":
        return note("Tanda negatif ikut keluar", ("neg", _d(n[1], log, depth + 1)))
    if t in ("+", "-"):
        res = (t, _d(n[1], log, depth + 1), _d(n[2], log, depth + 1))
        return note("Aturan jumlah" if t == "+" else "Aturan selisih", res, depth == 0)
    if t == "*":
        a, b = n[1], n[2]
        if not has_x(a):
            return note("Konstanta kali fungsi", ("*", a, _d(b, log, depth + 1)))
        if not has_x(b):
            return note("Fungsi kali konstanta", ("*", _d(a, log, depth + 1), b))
        da, db = _d(a, log, depth + 1), _d(b, log, depth + 1)
        return note("Aturan hasil kali $(uv)' = u'v + uv'$", ("+", ("*", da, b), ("*", a, db)))
    if t == "/":
        a, b = n[1], n[2]
        if not has_x(b):
            return note("Fungsi dibagi konstanta", ("/", _d(a, log, depth + 1), b))
        da, db = _d(a, log, depth + 1), _d(b, log, depth + 1)
        return note("Aturan hasil bagi $(u/v)' = (u'v - uv')/v^2$",
                    ("/", ("-", ("*", da, b), ("*", a, db)), ("^", b, ("n", 2))))
    if t == "^":
        a, e = n[1], n[2]
        if not has_x(e):
            da = _d(a, log, depth + 1)
            rule = "Aturan pangkat $(x^n)' = nx^{n-1}$" if a[0] == "x" else "Aturan pangkat + aturan rantai"
            res = ("*", ("*", e, ("^", a, ("-", e, ("n", 1)))), da)
            return note(rule, res)
        if not has_x(a):
            if a[0] == "n" and a[1] <= 0:
                raise ValueError("Basis harus positif untuk bentuk a^(fungsi x).")
            de = _d(e, log, depth + 1)
            if a == ("s", "e"):
                return note("Turunan $e^u = e^u \\cdot u'$", ("*", n, de))
            return note("Turunan $a^u = a^u \\ln a \\cdot u'$", ("*", ("*", n, ("f", "ln", a)), de))
        da, de = _d(a, log, depth + 1), _d(e, log, depth + 1)
        res = ("*", n, ("+", ("*", de, ("f", "ln", a)), ("/", ("*", e, da), a)))
        return note("Turunan pangkat umum $(u^v)' = u^v(v'\\ln u + v u'/u)$", res)
    if t == "f":
        name, u = n[1], n[2]
        du = _d(u, log, depth + 1)
        chain = " + aturan rantai" if u[0] != "x" else ""
        if name == "sin":
            return note("Turunan $\\sin u = \\cos u \\cdot u'$" + chain, ("*", ("f", "cos", u), du))
        if name == "cos":
            return note("Turunan $\\cos u = -\\sin u \\cdot u'$" + chain, ("neg", ("*", ("f", "sin", u), du)))
        if name == "tan":
            return note("Turunan $\\tan u = u'/\\cos^2 u$" + chain, ("/", du, ("^", ("f", "cos", u), ("n", 2))))
        if name == "exp":
            return note("Turunan $e^u = e^u \\cdot u'$" + chain, ("*", n, du))
        if name == "ln":
            return note("Turunan $\\ln u = u'/u$" + chain, ("/", du, u))
        if name == "log":
            return note("Turunan $\\log u = u'/(u \\ln 10)$" + chain,
                        ("/", du, ("*", u, ("f", "ln", ("n", 10)))))
        return note("Turunan $\\sqrt{u} = u'/(2\\sqrt{u})$" + chain, ("/", du, ("*", ("n", 2), n)))
    raise ValueError("Bentuk ini belum didukung untuk langkah simbolik.")


def derivative_steps(expr):
    """Turunan simbolik dengan langkah. Mengembalikan (baris Markdown, pohon turunan, pohon fungsi)."""
    f = simp(parse(expr))
    if not has_x(f):
        df = ("n", 0)
        return [f"**Fungsi:** $f(x) = {fmt(f)}$", "Fungsi konstan, jadi turunannya nol.",
                "**Hasil:** $f'(x) = 0$"], df, f
    log = []
    df = simp(_d(f, log, 0))
    lines = [f"**Fungsi:** $f(x) = {fmt(f)}$", "**Turunkan dengan aturan berikut:**"]
    shown = log[-12:]
    for i, (rule, node, res) in enumerate(shown, 1):
        lines.append(f"{i}. {rule}: $\\frac{{d}}{{dx}}\\left[{fmt(node)}\\right] = {fmt(simp(res))}$")
    lines.append(f"**Hasil:** $f'(x) = {fmt(df)}$")
    return lines, df, f
