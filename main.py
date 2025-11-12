from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def hello_world():
    return render_template("main.html")

@app.route('/test/<username>')
def test(username):
    return render_template("test.html", username=username)

@app.route('/form_test/')
def form_test():
    return render_template("form_test.html")

@app.route('/form-submit/')
def form_submit():
    uporabnisko_ime = request.args.get("username")
    geslo = request.args.get("geslo")

    # Povezava z bazo
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()

    # Uporabi poizvedbo, ki preveri tako uporabniško ime kot geslo
    query = "SELECT first_name, last_name FROM contacts WHERE first_name = ? AND last_name = ?"
    cursor.execute(query, (uporabnisko_ime, geslo))
    
    # Pridobi prvi rezultat
    user = cursor.fetchone()
    
    # Preveri, če so bili najdeni ustrezni podatki
    if user:
        return "Uspešna prijava, " + uporabnisko_ime
    else:
        return render_template("form_test.html", napaka="Napačno uporabniško ime ali geslo.")
        

    
@app.route('/view_db/')
def view_db():
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts;")
    return(cursor.fetchall())

@app.route('/registracija/')
def registracija():
    return render_template("registracija.html")

@app.route('/registracija-submit/')
def registracija_submit():
    uporabnisko_ime = request.args.get("username")
    geslo = request.args.get("geslo")
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    insert_command = 'INSERT INTO contacts (first_name, last_name) VALUES("'+uporabnisko_ime+'", "'+geslo+'")'
    print(insert_command)
    cursor.execute(insert_command)
    conn.commit()
    return "V izdelavi"

if __name__ == "__main__":
    app.run(debug=True)