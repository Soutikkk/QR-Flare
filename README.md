# 🚀 QR-Flare

> 🔥 **Ignite Your Links** - Generate beautiful, customizable QR codes instantly.

**QR-Flare** is a modern Flask-based web application that allows users to generate high-quality QR codes with custom styling and instant download support.

---

## ✨ Features

- 🎯 **Dynamic Input** – Generate QR codes from any text or URL
- 🎨 **Custom Colors** – Choose fill and background colors with color pickers
- 👀 **Live Preview** – View generated QR code instantly on the same page
- ⬇️ **One-Click Download** – Download QR as PNG using Flask `send_file`
- 🔄 **Session Persistence** – QR preview remains even after page reload
- ⏳ **Loading Indicator** – Smooth user experience with spinner feedback
- 📱 **Responsive Design** – Clean and mobile-friendly layout

---

## 🛠 Tech Stack

- **Backend:** Flask (Python)
- **QR Engine:** `qrcode`
- **Image Processing:** Pillow
- **Frontend:** HTML5, CSS3
- **Templating:** Jinja2

---

## 📂 Project Structure

```text
QR-Flare/
│
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── styles.css
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Soutikkk/QR-Flare.git
cd QR-Flare
```

### 2️⃣ Create Virtual Environment (Recommended)
```bash
python -m venv venv
```

**Activate it:**

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application
```bash
python app.py
```

Now open:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🧠 How It Works

1. **User submits** text or URL.
2. **Flask processes** input via `POST` request.
3. **QR code is generated** using:
   - `ERROR_CORRECT_H`
   - Custom fill and background colors
4. **Image is stored in memory** using `BytesIO`.
5. **Preview is rendered**.
6. **Download button triggers** native PNG streaming.
   *(No permanent file storage. Clean and efficient.)*

---

## 🎨 UI Philosophy

QR-Flare follows a minimal and modern design approach:

- ✨ **Clean spacing**
- 🌊 **Smooth interaction**
- 🌗 **High contrast color palette**
- 🎯 **Focus on usability and clarity**

---

## 🚀 Future Improvements

- 🔐 User accounts & QR history
- 📊 Scan analytics tracking
- 🖼 Logo inside QR codes
- 🎨 Gradient QR generation
- 🌙 Dark mode
- 📦 Export in SVG format
- ☁️ Deploy to cloud (Render / Railway)

---

## Screenshots

<img width="1316" height="761" alt="ss1" src="https://github.com/user-attachments/assets/7edd9986-0887-4127-a7e8-4265fcd1ed42" />


<img width="1024" height="855" alt="ss2" src="https://github.com/user-attachments/assets/4d332db0-6335-49a0-9d5a-8e043a0d9834" />


---


## 👨‍💻 Author

**Soutik Mandal**
- **GitHub:** [https://github.com/Soutikkk](https://github.com/Soutikkk)

---

## 📜 License

This project is open-source and available under the **MIT License**.

---

## ⭐ If You Like It

Give this repository a ⭐ on GitHub!
