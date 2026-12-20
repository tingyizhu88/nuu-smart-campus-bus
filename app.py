from flask import Flask, render_template_string, request

app = Flask(__name__)


@app.get("/healthz")
def health():
    return {"status": "ok", "mode": "demo"}


@app.get("/")
def home():
    time = request.args.get("time", "07:25")
    if time not in ("07:25", "07:41"):
        return "請選擇練習時間", 400
    return render_template_string("""<!doctype html>
<html lang="zh-Hant"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>聯大智慧校園公車｜搭車練習</title>
<style>
body{max-width:32rem;margin:10vh auto;padding:1rem;background:#f6f3eb;color:#214839;font:1.1rem/1.7 system-ui}
article{padding:1.3rem;background:white;border-radius:1rem}
strong{color:#874019}h1{font-size:1.55rem}b{font-size:2rem}
a{display:block;text-align:center;padding:.8rem;background:#214839;color:white;border-radius:.7rem;text-decoration:none}
</style>
<strong>搭車練習｜虛構班次，請勿用於實際搭車</strong>
<h1>苗栗火車站前站 → 八甲校區</h1>
<article>模擬時間 {{ time }} · 下一班<br>
{% if time == '07:25' %}
<b>07:40</b>　5815 往彎瓦
<p>練習提示：到前站廣場北側的候車亭等車。</p>
<a href="/?time=07:41">錯過這班，查下一班</a>
{% else %}
<b>08:20</b>　延長專車
<p>07:40 的模擬班次已發車。</p>
<a href="/">重新練習</a>
{% endif %}
</article></html>""", time=time)
