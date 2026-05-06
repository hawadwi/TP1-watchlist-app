import os 
from flask import Flask, jsonify, request 
from flask_cors import CORS 
 
app = Flask(__name__) 
CORS(app) 
 
# Baca dari Environment Variables (JANGAN HARDCODE!)
nama_owner = os.environ.get('NAMA_PRAKTIKAN', 'Misterius') 
nim_owner = os.environ.get('NIM_PRAKTIKAN', '00000000') 
 
# Tema: TXT Variety Show Watchlist
katalog_data = { 
    "judul_katalog": f"TXT Variety Show Watchlist Milik {nama_owner}-{nim_owner}", 
    "pemilik": nama_owner, 
    "nim": nim_owner, 
    "items": [ 
        "TO DO X TXT Ep. 73 - World's Best Spring Fairy Contest", 
        "TO DO X TXT Ep. 83 - Fly, TXT!", 
        "TO DO X TXT Ep. 122 - BETTER WATCH OUT", 
        "TO DO X TXT Ep. 139 - Wari Wari Sports Day" 
    ] 
} 
 
@app.route('/api/info', methods=['GET']) 
def get_info(): 
    return jsonify(katalog_data) 
 
@app.route('/api/add-item', methods=['POST']) 
def add_item(): 
    new_item = request.json.get('item') 
    if new_item: 
        katalog_data["items"].append(new_item) 
        return jsonify({
            "message": "Episode berhasil ditambahkan ke watchlist!", 
            "items": katalog_data["items"]
        }), 201 
    return jsonify({"error": "Data tidak valid"}), 400 
 
if __name__ == '__main__': 
    app.run(host='0.0.0.0', port=5000)