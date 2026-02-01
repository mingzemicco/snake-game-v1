from flask import Flask, render_template_string, send_from_directory
import os

app = Flask(__name__)

# Lire le contenu du fichier index.html
def get_index_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/')
def index():
    html_content = get_index_html()
    return render_template_string(html_content)

# Servir le fichier index.html à partir de la racine
@app.route('/<path:path>')
def static_files(path):
    if path == 'index.html':
        return index()
    else:
        return send_from_directory('.', path)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))