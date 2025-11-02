from flask import Flask, render_template, request
import random

app = Flask(__name__)

gercekler_listesi = [
    "Elon Musk, sosyal ağların içeriği görüntülemek için mümkün olduğunca fazla zaman harcamamız için bizi platformun içinde tutmak üzere tasarlandığını iddia ediyor.",
    "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası akıllı telefonlarına bağımlı olduğunu düşünüyor.",
    "Sosyal ağların olumlu ve olumsuz yanları var ve bu platformları kullanırken her ikisinin de farkında olmalıyız.",
    "Teknoloji bağımlılığı çalışması, modern bilimsel araştırmanın en alakalı alanlarından biridir."
]

@app.route("/")
def index():
    return render_template('end.html')

@app.route("/rastgele_gercek")
def rastgele_gercek():
    return f'<p>{random.choice(gercekler_listesi)}</p>'

# Form sayfası
@app.route("/form")
def form():
    return render_template('form.html')

# Form sonuçları
@app.route('/submit', methods=['GET', 'POST'])
def submit_form():
    # Formdan gelen verileri al
    name = request.form['name']
    email = request.form['email']
    address = request.form['address']
    date = request.form['date']
    
    # Verileri txt dosyasına kaydet (ödev)
    with open('form_data.txt', 'a', encoding='utf-8') as f:
        f.write(f"\n--- Yeni Form Girişi ---\n")
        f.write(f"Ad Soyad: {name}\n")
        f.write(f"E-posta: {email}\n")
        f.write(f"Adres: {address}\n")
        f.write(f"Tarih: {date}\n")
        f.write(f"------------------------\n")
    
    # Verilerinizi kaydedebilir veya e-posta ile gönderebilirsiniz
    return render_template('form_result.html', name=name, email=email, date=date, address=address)

app.run(debug=True)