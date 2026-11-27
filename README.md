# รายงานแบบฝึกหัด Socket API & Docker (Assignment 1 & 2)

**ข้อมูลผู้จัดทำ**
* **ชื่อ-นามสกุล:** [บุญฤทธิ์ จันทะอ่อน]
* **รหัสนักศึกษา:** [6814951006]
* **กลุ่ม/เซคชัน:** [Sec-3]

---

## 🛠️ แบบฝึกหัดที่ 1: ระบบ Chat ด้วย Docker (2 Clients & 1 Server)

### คำอธิบายการทำงาน
ระบบแชทนี้ประยุกต์ใช้ Socket API แบบ TCP ในการส่งข้อมูลระหว่าง Client 2 ตัว ผ่าน Server กลาง โดยรันอยู่ในรูปแบบของ Docker Multi-container และใช้ Docker Compose ในการจัดการ

### ขั้นตอนการเริ่มทำงาน (How to run)
1. เปิด Terminal และเข้าไปที่โฟลเดอร์แบบฝึกหัดที่ 1:
   ```bash
   cd exercise-1
   ```
2. สั่งรันคอนเทนเนอร์ทั้งหมดผ่าน Docker Compose:
   ```bash
   docker compose up --build
   ```
3. การเข้าใช้งาน Client:
   * เปิด Terminal ใหม่เพื่อเข้าคอนเทนเนอร์ Client 1:
     ```bash
     docker exec -it chat_client1 python client.py
     ```
   * เปิด Terminal ใหม่เพื่อเข้าคอนเทนเนอร์ Client 2:
     ```bash
     docker exec -it chat_client2 python client.py
     ```
4. หยุดการทำงานของคอนเทนเนอร์:
   ```bash
   docker compose down
   ```

---

## 🌐 แบบฝึกหัดที่ 2: Web Application (Flask) เชื่อมต่อ Socket Server

### คำอธิบายการทำงาน
ระบบนี้เชื่อมต่อระหว่างเว็บแอปพลิเคชันที่พัฒนาด้วย Python Flask (`web_app`) และ Socket Server (`socket_server`) ผ่านเครือข่ายภายในของ Docker โดยรับข้อความจากหน้าเว็บ ส่งต่อไปประมวลผลที่ Socket Server แล้วนำผลลัพธ์กลับมาแสดงผลบนหน้าเว็บ

### ขั้นตอนการเริ่มทำงาน (How to run)
1. เปิด Terminal และเข้าไปที่โฟลเดอร์แบบฝึกหัดที่ 2:
   ```bash
   cd exercise-2
   ```
2. สั่ง Build และรันคอนเทนเนอร์ทั้งหมดผ่าน Docker Compose:
   ```bash
   docker compose up --build
   ```
3. ตรวจสอบการทำงานใน Terminal:
   * คอนเทนเนอร์ `socket_server` แสดงข้อความ `Socket server is running and waiting for connections...`
   * คอนเทนเนอร์ `web_app` รัน Flask สำเร็จบนพอร์ต `5000`

### การทดสอบผ่านเว็บเบราว์เซอร์
1. เปิดเว็บเบราว์เซอร์และไปที่ `http://localhost:5000`
2. กรอกข้อความลงในฟอร์มบนหน้าเว็บ แล้วกดปุ่ม **Send**
3. ระบบจะส่งข้อความไปยัง `socket_server` ผ่าน Flask และแสดงข้อความตอบกลับบนหน้าเว็บ

### การหยุดการทำงาน
กด `Ctrl + C` ใน Terminal ที่กำลังรันอยู่ หรือใช้คำสั่ง:
```bash
docker compose down
```