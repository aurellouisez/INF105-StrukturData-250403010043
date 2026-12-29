# PRAKTIKUM 10
## Implementasi Binary Heap (Min_Max-Heap), Heapify Up_Down, & ADT Priority Queue
Nama  : [Aurel Louise Zafina]
NIM   : [250403010043]
Kelas : [A]
Mengapa struktur Binary Heap sangat ideal direpresentasikan menggunakan Array 1D tanpa pointer (left/right) seperti pada Binary Search Tree?
    Binary Heap sangat ideal menggunakan Array 1D karena bentuk pohonnya selalu berupa Complete Binary Tree, yaitu pohon yang setiap levelnya terisi penuh kecuali level terakhir, dan pengisian pada level terakhir dilakukan dari kiri ke kanan. Dengan bentuk tersebut, posisi parent dan child dapat ditentukan menggunakan rumus indeks tanpa memerlukan pointer. Pada indeks 0-based, parent dapat dihitung dengan rumus (i-1)//2, child kiri dengan 2*i+1, dan child kanan dengan 2*i+2. Representasi ini lebih hemat memori karena tidak memerlukan penyimpanan pointer pada setiap node, serta memudahkan proses insert dan extract melalui Heapify Up dan Heapify Down.
Diberikan Max-Heap Array: [90, 80, 70, 30, 10, 60, 50]. Tuliskan perubahan isi Array langkah demi langkah saat dilakukan operasi insert(95) lalu dilanjutkan dengan extract_max()!
A. Operasi insert(95)
Array awal:
[90, 80, 70, 30, 10, 60, 50]
1. Angka 95 ditambahkan ke posisi terakhir array.
[90, 80, 70, 30, 10, 60, 50, 95]
2. Angka 95 dibandingkan dengan parent-nya, yaitu 30. Karena 95 lebih besar, keduanya ditukar.
[90, 80, 70, 95, 10, 60, 50, 30]
3. Angka 95 dibandingkan dengan parent berikutnya, yaitu 80. Karena 95 lebih besar, keduanya ditukar.
[90, 95, 70, 80, 10, 60, 50, 30]
4. Angka 95 dibandingkan dengan root 90. Karena 95 lebih besar, keduanya ditukar.
[95, 90, 70, 80, 10, 60, 50, 30]
Hasil insert(95)
[95, 90, 70, 80, 10, 60, 50, 30]
B. Operasi extract_max()
1. Elemen terbesar, yaitu 95 pada root, dihapus. Elemen terakhir 30 dipindahkan ke root.
[30, 90, 70, 80, 10, 60, 50]
2. Angka 30 dibandingkan dengan child kiri 90 dan child kanan 70. Karena 90 paling besa, 30 ditukar dengan 90.
[90, 30, 70, 80, 10, 60, 50]
3. Angka 30 dibandingkan dengan child 80 dan 10. Karena 80 lebih besar, 30 ditukar dengan 80.
[90, 80, 70, 30, 10, 60, 50]
4. Heap sudah memenuhi sifat Max-Heap sehingga proses berhenti.
Hasil extract_max()
[90, 80, 70, 30, 10, 60, 50]
Pertanyaan Analisis 3 (Halaman 6)
Mengapa kita menyertakan variabel self._counter di dalam tuple (priority, self._counter, task_name) saat memasukkannya ke dalam MinHeap? Apa yang terjadi jika dua tugas memiliki nilai prioritas yang sama tanpa adanya self._counter?
    Variabel self._counter digunakan sebagai tie-breaker untuk menjaga urutan FIFO (First In First Out) ketika terdapat dua tugas dengan nilai prioritas yang sama. Counter akan bertambah setiap kali tugas dimasukkan, sehingga tugas yang masuk lebih dahulu memiliki nilai counter lebih kecil dan akan dikeluarkan lebih dahulu dari MinHeap. Jika tidak menggunakan counter, MinHeap akan membandingkan elemen berikutnya dalam tuple, yaitu task_name, sehingga urutan tugas dengan prioritas sama dapat ditentukan berdasarkan nama tugas, bukan urutan masuknya. Dengan adanya counter, penjadwalan menjadi lebih stabil, adil, dan sesuai urutan kedatangan tugas.

# STUDI KASUS
1. Jika indeks Fajar berada di indeks ke-4, tentukan secara matematis indeks Parent, Left Child, dan Right Child-nya menggunakan rumus 0-based index!
Pada Binary Heap dengan sistem indeks 0-based, digunakan rumus:
- Parent = (i-1)//2
- Left Child = 2i+1
- Right Child = 2i+2
Diketahui indeks Fajar i=4.
Perhitungan:
Parent:
(4-1)//2=3//2=1

Left Child:
2(4)+1=9

Right Child:
2(4)+2=10
Kesimpulan:
- Parent Fajar berada di indeks 1.
- Left Child Fajar berada di indeks 9.
- Right Child Fajar berada di indeks 10.
Indeks 9 dan 10 belum tentu berisi elemen karena bergantung pada jumlah data dalam heap.
2. Mengapa saat extract_min() dipanggil, kita memindahkan elemen paling akhir ke indeks 0 lalu mendorongnya turun (sift-down), alih-alih langsung menghapus indeks 0 dan menggeser semua elemen ke kiri?
Saat extract_min() dipanggil, elemen pada indeks 0 atau root dihapus karena merupakan elemen dengan prioritas paling tinggi. Kemudian elemen terakhir dipindahkan ke indeks 0 untuk mengisi posisi root yang kosong. Cara ini dilakukan agar struktur Complete Binary Tree tetap terjaga tanpa perlu menggeser seluruh elemen array. Setelah itu, proses sift-down dilakukan untuk mengembalikan aturan Min-Heap, yaitu nilai prioritas parent harus lebih kecil atau sama dengan nilai prioritas anaknya. Jika elemen root langsung dihapus dan semua elemen digeser ke kiri, proses penggeseran akan membutuhkan waktu O(n). Sedangkan dengan memindahkan elemen terakhir ke root dan melakukan sift-down, prosesnya hanya membutuhkan O(log n).