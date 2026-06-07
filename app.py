from flask import Flask, render_template, request
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import hashlib
import base64

app = Flask(__name__)

KEY = b'abcdefghijklmnop'

@app.route('/', methods=['GET', 'POST'])
def index():
    encrypted_text = ""
    decrypted_text = ""
    hashed_text = ""

    if request.method == 'POST':
        text = request.form['text']

        # AES Encryption
        cipher = AES.new(KEY, AES.MODE_ECB)
        encrypted = cipher.encrypt(pad(text.encode(), AES.block_size))
        encrypted_text = base64.b64encode(encrypted).decode()

        # AES Decryption
        decrypted = unpad(cipher.decrypt(base64.b64decode(encrypted_text)), AES.block_size)
        decrypted_text = decrypted.decode()

        # SHA-256 Hashing
        hashed_text = hashlib.sha256(text.encode()).hexdigest()

    return render_template(
        'index.html',
        encrypted=encrypted_text,
        decrypted=decrypted_text,
        hashed=hashed_text
    )

if __name__ == '__main__':
    app.run(debug=True)