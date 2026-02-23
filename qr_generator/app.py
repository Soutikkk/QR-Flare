from flask import Flask, render_template, request, send_file
import qrcode
import qrcode.constants
from PIL import Image
from io import BytesIO

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        data = request.form.get("data", "").strip()
        fill_color = request.form.get("fill_color", "#000000")
        back_color = request.form.get("back_color", "#ffffff")
        download = request.form.get("download", "false").lower() == "true"
        
        if not data:
            return "Please provide text or a URL.", 400

        try:
            # Create QR Code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )

            qr.add_data(data)
            qr.make(fit=True)

            img = qr.make_image(fill_color=fill_color, back_color=back_color)
        except Exception as e:
            # Fallback for invalid input
            img = qrcode.make(data)

        # Save image in memory
        img_io = BytesIO()
        img.save(img_io, 'PNG')
        img_io.seek(0)
        
        # Ensure download button triggers file download instead of display
        return send_file(img_io, mimetype='image/png', as_attachment=download, download_name="qrcode.png")

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
