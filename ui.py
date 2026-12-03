"""Kit komponen bersama untuk semua tool: panel, kontrol segmen, contoh cepat, ubin nilai, pengukur."""
from html import escape

import streamlit as st


def panel(key):
    """Kartu kaca berisi masukan atau hasil. Pakai: with ui.panel('bmi_in'): ..."""
    return st.container(key=f"panel_{key}")


def seg(label, options, key, default=None, fmt=None):
    """Pilihan mode berbentuk tombol segmen (jatuh ke radio horizontal di Streamlit lama)."""
    options = list(options)
    default = options[0] if default is None else default
    fmt = fmt or str
    if len(options) > 4 and hasattr(st, "pills"):
        v = st.pills(label, options, default=default, key=key, format_func=fmt, label_visibility="collapsed")
        return default if v is None else v
    if hasattr(st, "segmented_control"):
        v = st.segmented_control(label, options, default=default, key=key, format_func=fmt, label_visibility="collapsed")
        return default if v is None else v
    return st.radio(label, options, index=options.index(default), key=key, format_func=fmt, horizontal=True,
                    label_visibility="collapsed")


def _apply(values):
    for k, v in values.items():
        st.session_state[k] = v


def presets(prefix, items):
    """Baris 'Coba contoh': items = [(label, {kunci_state: nilai})]. Mengisi masukan dengan satu ketukan."""
    table = dict(items)
    labels = [label for label, _ in items]
    if hasattr(st, "pills"):
        def _on():
            sel = st.session_state.get(f"{prefix}_pre")
            if sel in table:
                _apply(table[sel])
            st.session_state[f"{prefix}_pre"] = None
        st.pills("Coba contoh", labels, key=f"{prefix}_pre", on_change=_on, label_visibility="collapsed")
    else:
        cols = st.columns(len(items))
        for i, (label, values) in enumerate(items):
            cols[i].button(label, key=f"{prefix}_p{i}", on_click=_apply, args=(values,))


def callout(text, icon="💡"):
    st.markdown(f'<div class="callout"><span aria-hidden="true">{icon}</span> {escape(text)}</div>', unsafe_allow_html=True)


def kv(items):
    """Ubin nilai: items = [(label, nilai)]."""
    body = "".join(f'<div class="kv-i"><span>{escape(str(l))}</span><b>{escape(str(v))}</b></div>' for l, v in items)
    st.markdown(f'<div class="kv">{body}</div>', unsafe_allow_html=True)


def swatches(colors):
    """Deretan kotak warna: colors = [(hex, keterangan)]."""
    body = "".join(f'<div class="sw"><i style="background:{escape(h)}"></i><b>{escape(h.upper())}</b><small>{escape(lbl)}</small></div>'
                   for h, lbl in colors)
    st.markdown(f'<div class="sw-row">{body}</div>', unsafe_allow_html=True)


def gauge(value, lo, hi, bands, marks=(), label=""):
    """Pengukur berwarna dengan penanda posisi. bands = [(batas_atas, warna)], marks = [teks label bawah]."""
    def pos(v):
        return max(0.0, min(100.0, (v - lo) / (hi - lo) * 100))
    stops, prev = [], 0.0
    for upper, color in bands:
        p = pos(upper)
        stops.append(f"{color} {prev:.1f}% {p:.1f}%")
        prev = p
    grad = "linear-gradient(90deg," + ",".join(stops) + ")"
    lbls = "".join(f"<span>{escape(t)}</span>" for t in marks)
    st.markdown(f'<div class="gauge" role="img" aria-label="{escape(label)}" style="background:{grad}">'
                f'<div class="gauge-pin" style="left:{pos(value):.1f}%"><span>{escape(label)}</span></div></div>'
                f'<div class="gauge-lbl">{lbls}</div>', unsafe_allow_html=True)


def html(block):
    st.markdown(block, unsafe_allow_html=True)
