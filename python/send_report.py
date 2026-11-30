# -*- coding: utf-8 -*-
"""Send daily HTML report email after YouTube ETL.
Env: MAIL_USER, MAIL_PASS (Gmail app password), MAIL_TO,
     STATUS (success|failure), TRIGGER, REPO, RUN_URL, DRY_RUN=1 -> write email_preview.html only
"""
import os
import smtplib
import ssl
from datetime import datetime, timedelta, timezone
from email import encoders
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from html import escape
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
LOGO = ROOT / "dishantlogo.png"  # logo path, change if you store it elsewhere
PBIX = ROOT / "powerbi" / "YT_Creator_Analytics.pbix"

# palette: midnight black, pure white, light green accent, dark green surface
BLACK = "#0A0B10"
WHITE = "#FFFFFF"
GREEN = "#65D873"      # accent: labels, badge, borders, links
HEAD = "#1E3930"       # dark green: page bg, header, footer
GREEN_DK = "#2F9E41"   # darker green, readable on white
MUTED = "#6B7280"
BORDER = "#E2E8E3"
DIVIDER = "#EEF1EE"
SOFT = "#F6F8F6"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
IST = timezone(timedelta(hours=5, minutes=30))


def fmt(n):
    n = float(n)
    for div, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(n) >= div:
            return f"{n / div:.2f}".rstrip("0").rstrip(".") + suf
    return f"{int(n)}"


def delta_txt(n):
    if n is None:
        return "n/a"
    sign = "+" if n >= 0 else "-"
    return f"{sign}{fmt(abs(n))}"


def load():
    ch = pd.read_csv(DATA / "youtube_channels.csv")
    vid = pd.read_csv(DATA / "youtube_videos.csv")
    hist = pd.read_csv(DATA / "youtube_history.csv")
    return ch, vid, hist


def growth(hist):
    """latest vs previous snapshot, per channel. None if <2 snapshots"""
    dates = sorted(hist["Snapshot_Date"].unique())
    if len(dates) < 2:
        return None, dates[-1] if dates else "n/a", None
    last, prev = dates[-1], dates[-2]
    a = hist[hist["Snapshot_Date"] == last].set_index("Channel_ID")
    b = hist[hist["Snapshot_Date"] == prev].set_index("Channel_ID")
    j = a.join(b, lsuffix="_n", rsuffix="_p", how="inner")
    j["dSubs"] = j["Subscribers_n"] - j["Subscribers_p"]
    j["dViews"] = j["Views_n"] - j["Views_p"]
    j["Channel_Name"] = j["Channel_Name_n"]
    return j.reset_index(), last, prev


def card(label, value, sub=""):
    return (
        f'<td width="25%" valign="top" style="padding:0 5px;">'
        f'<table width="100%" cellpadding="0" cellspacing="0" style="background:{WHITE};'
        f'border:1px solid {BORDER};border-top:4px solid {GREEN};border-radius:8px;'
        f'border-collapse:separate;"><tr><td valign="top" style="padding:15px 12px;">'
        f'<div style="font-size:9px;color:{MUTED};text-transform:uppercase;white-space:nowrap;'
        f'letter-spacing:1px;font-weight:800;">{escape(label)}</div>'
        f'<div style="font-size:22px;line-height:30px;font-weight:800;color:{BLACK};'
        f'padding-top:6px;white-space:nowrap;">{escape(value)}</div>'
        f'<div style="font-size:11px;font-weight:700;color:{GREEN_DK};padding-top:2px;'
        f'white-space:nowrap;">{escape(sub)}</div>'
        f'</td></tr></table></td>'
    )


def section(title):
    return (
        f'<tr><td style="padding:30px 30px 11px;"><div style="padding-bottom:8px;'
        f'border-bottom:2px solid {GREEN};font-size:11px;font-weight:900;color:{BLACK};'
        f'text-transform:uppercase;letter-spacing:1.5px;">{escape(title)}</div></td></tr>'
    )


def table(headers, rows):
    th = "".join(
        f'<th align="{"left" if i == 0 else "right"}" style="padding:12px 14px;color:{MUTED};'
        f'font-size:10px;letter-spacing:1px;background:{SOFT};border-bottom:1px solid {BORDER};'
        f'text-transform:uppercase;font-weight:800;">{escape(h)}</th>'
        for i, h in enumerate(headers))
    body = ""
    n = len(rows)
    for k, r in enumerate(rows):
        b = "" if k == n - 1 else f"border-bottom:1px solid {DIVIDER};"
        tds = "".join(
            f'<td align="{"left" if i == 0 else "right"}" style="padding:13px 14px;'
            f'color:{BLACK};font-size:13px;font-weight:{700 if i == 0 else 600};{b}">'
            f'{escape(str(c))}</td>' for i, c in enumerate(r))
        body += f"<tr>{tds}</tr>"
    return (
        f'<tr><td style="padding:0 30px;"><table width="100%" cellpadding="0" cellspacing="0" '
        f'style="background:{WHITE};border:1px solid {BORDER};border-radius:8px;'
        f'border-collapse:separate;overflow:hidden;"><tr>{th}</tr>{body}</table></td></tr>'
    )


def button(text, url, bg, fg):
    return (f'<a href="{escape(url)}" style="background:{bg};border:2px solid {bg};color:{fg};'
            f'text-decoration:none;font-size:13px;font-weight:800;padding:12px 22px;'
            f'border-radius:7px;display:inline-block;margin:0 5px;">{escape(text)}</a>')


def build_html(status, trigger, repo, run_url, logo_src=None, attached=False):
    now = datetime.now(IST).strftime("%d %b %Y, %I:%M %p IST")
    ok = status.lower() == "success"
    badge_bg = GREEN if ok else "#4B4D52"
    badge_fg = BLACK if ok else WHITE
    badge = "SUCCESS" if ok else "FAILED"

    logo = (
        f'<td width="150" align="right" valign="middle" style="padding-left:20px;">'
        f'<img src="{escape(logo_src)}" width="150" alt="YT-REX-Analytics" '
        f'style="display:block;border:0;width:150px;height:auto;"></td>'
        if logo_src else ""
    )

    head = (
        f'<tr><td bgcolor="{HEAD}" style="background:{HEAD};padding:30px 34px 28px;'
        f'border-bottom:5px solid {GREEN};"><table width="100%" cellpadding="0" cellspacing="0"><tr>'
        f'<td valign="middle">'
        f'<div style="font-size:11px;color:{GREEN};letter-spacing:2px;font-weight:800;">YT-REX-Analytics</div>'
        f'<div style="font-size:28px;line-height:34px;font-weight:800;color:{WHITE};padding-top:7px;">'
        f'Creator Analytics</div>'
        f'<div style="padding-top:18px;"><span style="background:{badge_bg};color:{badge_fg};'
        f'font-size:10px;font-weight:800;letter-spacing:1px;padding:6px 12px;border-radius:20px;">{badge}</span>'
        f'<span style="color:#A9ADB5;font-size:12px;padding-left:10px;">{escape(now)}</span></div></td>'
        f'{logo}</tr></table></td></tr>')

    body = ""
    if not ok:
        body = (f'<tr><td style="padding:24px 30px 0;"><table width="100%" cellpadding="0" cellspacing="0" '
                f'style="background:{SOFT};border:1px solid {BORDER};border-left:4px solid {BLACK};'
                f'border-radius:5px;border-collapse:separate;"><tr>'
                f'<td style="padding:14px 16px;color:{BLACK};font-size:14px;line-height:21px;">'
                f'Daily ETL <b>failed</b>. CSVs were not updated. '
                f'Open the run log to see the error.</td></tr></table></td></tr>')
    else:
        ch, vid, hist = load()
        g, last, prev = growth(hist)
        tot_subs, tot_views = ch["Subscribers"].sum(), ch["Views"].sum()
        d_subs = int(g["dSubs"].sum()) if g is not None else None
        d_views = int(g["dViews"].sum()) if g is not None else None

        body += ('<tr><td style="padding:26px 25px 0"><table width="100%" cellpadding="0" cellspacing="0"><tr>'
                 + card("Channels", str(len(ch)), f"snapshot {last}")
                 + card("Subscribers", fmt(tot_subs), delta_txt(d_subs) + " vs prev")
                 + card("Total views", fmt(tot_views), delta_txt(d_views) + " vs prev")
                 + card("Videos", f"{len(vid):,}", "tracked")
                 + "</tr></table></td></tr>")

        top = ch.sort_values("Subscribers", ascending=False).head(5)
        body += section("Top 5 channels by subscribers")
        body += table(["Channel", "Subscribers", "Views"],
                      [(r.Channel_Name, fmt(r.Subscribers), fmt(r.Views)) for r in top.itertuples()])

        if g is not None:
            rise = g.sort_values("dViews", ascending=False).head(5)
            body += section(f"Top movers by views \u00b7 {prev} \u2192 {last}")
            body += table(["Channel", "Views gained", "Subs gained"],
                          [(r.Channel_Name, delta_txt(int(r.dViews)), delta_txt(int(r.dSubs))) for r in rise.itertuples()])
        else:
            body += (f'<tr><td style="padding:16px 30px;color:{MUTED};font-size:12px">'
                     f'Growth section appears after 2+ daily snapshots.</td></tr>')

        cutoff = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%d")
        recent = vid[vid["Published_date"] >= cutoff].sort_values("Views", ascending=False).head(5)
        if not recent.empty:
            body += section("Top new videos \u00b7 last 7 days")
            body += table(["Video", "Views", "Likes"],
                          [((r.VideoTitle[:55] + "\u2026") if len(r.VideoTitle) > 55 else r.VideoTitle,
                            fmt(r.Views), fmt(r.Likes)) for r in recent.itertuples()])

    pbix = f"https://github.com/{repo}/raw/main/powerbi/YT_Creator_Analytics.pbix"
    btns = button("View run log", run_url, BLACK, WHITE) + button("Open repo", f"https://github.com/{repo}", BLACK, WHITE)
    if ok and not attached:
        btns += button("Download dashboard", pbix, GREEN, BLACK)
    note = "Full Power BI dashboard is attached.<br><br>" if (ok and attached) else ""
    foot = (f'<tr><td align="center" style="padding:34px 30px 26px">{btns}</td></tr>'
            f'<tr><td align="center" bgcolor="{HEAD}" style="background:{HEAD};padding:24px 30px 28px;'
            f'border-top:4px solid {GREEN};color:#A9ADB5;font-size:10px;line-height:15px;">'
            f'{note}Auto-sent by <strong style="color:{WHITE};">GitHub Actions</strong> &middot; '
            f'<a href="https://github.com/DishantBhere" style="color:{GREEN};text-decoration:none;'
            f'font-weight:800;">Dishant Bhere</a></td></tr>')

    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">'
            f'<meta name="color-scheme" content="light only"><title>YT-REX-ANALYTICS</title></head>'
            f'<body style="margin:0;padding:0;background:{HEAD};">'
            f'<table width="100%" cellpadding="0" cellspacing="0" bgcolor="{HEAD}" style="background:{HEAD};"><tr>'
            f'<td align="center" style="padding:32px 12px;">'
            f'<table width="640" cellpadding="0" cellspacing="0" style="max-width:640px;width:100%;'
            f'background:{WHITE};border:2px solid {GREEN};border-radius:14px;border-collapse:separate;'
            f'overflow:hidden;font-family:{FONT};color:{BLACK};">'
            f'{head}{body}{foot}</table></td></tr></table></body></html>')


def main():
    status = os.environ.get("STATUS", "success")
    trigger = os.environ.get("TRIGGER", "manual")
    repo = os.environ.get("REPO", "DishantBhere/YT-AUTO")
    run_url = os.environ.get("RUN_URL", f"https://github.com/{repo}/actions")

    has_logo = LOGO.exists()
    dry = os.environ.get("DRY_RUN") == "1"
    logo_src = (LOGO.name if dry else "cid:logo") if has_logo else None
    has_pbix = status.lower() == "success" and PBIX.exists()
    html = build_html(status, trigger, repo, run_url, logo_src, has_pbix)

    if dry:
        out = ROOT / "email_preview.html"
        out.write_text(html, encoding="utf-8")
        print(f"preview written: {out}")
        return

    user, pw, to = (os.environ.get(k) for k in ("MAIL_USER", "MAIL_PASS", "MAIL_TO"))
    if not (user and pw and to):
        raise SystemExit("MAIL_USER / MAIL_PASS / MAIL_TO missing")

    subject = f"[YT-REX-ANALYTICS] {'Daily report' if status.lower() == 'success' else 'ETL FAILED'} \u00b7 {datetime.now(IST):%d %b %Y}"
    msg = MIMEMultipart("mixed")
    msg["Subject"], msg["From"], msg["To"] = subject, f"YT-Rex-Analytics <{user}>", to
    rel = MIMEMultipart("related")
    alt = MIMEMultipart("alternative")
    alt.attach(MIMEText("HTML email. Open in an HTML-capable client.", "plain"))
    alt.attach(MIMEText(html, "html", "utf-8"))
    rel.attach(alt)
    if has_logo:
        img = MIMEImage(LOGO.read_bytes(), _subtype="png")
        img.add_header("Content-ID", "<logo>")
        img.add_header("Content-Disposition", "inline", filename=LOGO.name)
        rel.attach(img)
    msg.attach(rel)
    if has_pbix:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(PBIX.read_bytes())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", "attachment", filename=PBIX.name)
        msg.attach(part)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context()) as s:
        s.login(user, pw)
        s.sendmail(user, [a.strip() for a in to.split(",")], msg.as_string())
    print("email sent")


if __name__ == "__main__":
    main()