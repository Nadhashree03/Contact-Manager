from flask import Flask, render_template, request, redirect

app = Flask(__name__)

contacts = []

@app.route('/')
def home():
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['POST'])
def add_contact():
    name = request.form['name']
    phone = request.form['phone']
    email = request.form['email']

    if not phone.isdigit() or len(phone) != 10:
        return "Invalid phone number! Enter a 10-digit number."

    contact = {
        'name': name,
        'phone': phone,
        'email': email
    }

    contacts.append(contact)
    return redirect('/')

@app.route('/search')
def search_contact():
    name = request.args.get('name', '')
    results = []

    for contact in contacts:
        if name.lower() in contact['name'].lower():
            results.append(contact)

    return render_template('index.html', contacts=results)

@app.route('/delete/<int:index>')
def delete_contact(index):
    contacts.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)