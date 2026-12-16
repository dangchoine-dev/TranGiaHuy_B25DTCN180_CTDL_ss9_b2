Phan tich va thiet ke bai Lich su xem Galaxy Play

1 Input output va luong chuong trinh
Chuong trinh dung vong lap while True hien menu chinh nhap sai thi bao loi va quay lai menu chon 5 thi thoat
Chuc nang 1 goi menu phu chon 1 thi in nguoc tu tail ve head bang to_text_backward chon 2 thi in xuoi tu head den tail bang to_text kem so muc hien co
Chuc nang 2 nhan ten phim tu 1 den 40 ky tu neu lich su da du 6 muc thi goi remove_first de bo muc cu nhat o dau roi goi add_last them phim moi vao cuoi
Chuc nang 3 neu lich su rong thi bao loi nguoc lai goi remove_last de xoa muc vua xem o cuoi
Chuc nang 4 neu lich su da du 6 muc thi tu choi bao loi nguoc lai kiem tra ten hop le roi goi add_first de chen muc cu vao dau lich su

2 So do lien ket khi xoa 3 node va 1 node
Khi co 3 node A B C thi head tro vao A va tail tro vao C
Sau khi goi remove_first thi head doi sang B va B.prev gan thanh None con C van la tail
Sau khi goi remove_last thi tail lui ve B va B.next gan thanh None con A van la head
Khi chi co 1 node A thi ca head va tail deu tro vao A
Sau khi goi remove_first hoac remove_last thi ca head va tail deu duoc gan ve None va size ve 0

3 So sanh danh sach lien ket don va danh sach lien ket doi

Thao tac | Danh sach don | Danh sach doi
--- | --- | ---
add_first | O 1 | O 1
add_last | O 1 | O 1
remove_first | O 1 | O 1
remove_last | O n | O 1
In moi nhat truoc | O n | O n

Danh sach lien ket doi ton them bo nho cho 1 con tro prev tren moi node nhung giup thao tac remove_last giam tu O n xuong O 1 va in nguoc tu tail ma khong can dao danh sach