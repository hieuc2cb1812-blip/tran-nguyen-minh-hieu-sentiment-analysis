HUONG DAN CHAY WEBSITE PHAN TICH CAM XUC

1. Giai nen Website_Phan_tich_cam_xuc.zip.
2. Lay 2 file mo hinh tu sentiment_analysis_results.zip:
   - best_sentiment_model.pkl
   - tfidf_vectorizer.pkl
3. Copy 2 file tren vao cung thu muc voi app.py.
   Cau truc thu muc:
   Website_Phan_tich_cam_xuc/
      app.py
      requirements.txt
      best_sentiment_model.pkl
      tfidf_vectorizer.pkl
      templates/index.html
      static/style.css
4. Cai Python (neu may chua co), mo Command Prompt tai thu muc nay.
5. Chay lenh:
   pip install -r requirements.txt
6. Chay website:
   python app.py
7. Mo trinh duyet va truy cap:
   http://127.0.0.1:5000

LUU Y:
- Website su dung dung mo hinh va bo TF-IDF duoc luu tu notebook code_cuoi_ki.ipynb.
- Notebook tu dong chon mo hinh co F1-score cao nhat trong ba mo hinh Naive Bayes,
  Logistic Regression va SVM.
- Neu chua copy du 2 file .pkl, website se hien thong bao thieu mo hinh.
- Notebook tien xu ly chuoi theo ky tu a-z, nen website hien tai phu hop nhat voi
  van ban tieng Anh nhu du lieu Sentiment140.


BO SUNG: Hai file mo hinh .pkl da duoc dat san cung thu muc voi app.py.
