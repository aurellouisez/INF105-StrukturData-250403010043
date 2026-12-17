# PRAKTIKUM 11
## Pemodelan Graf (Adjacency Matrix & List) dan Algoritma Traversal (BFS & DFS)
Nama  : [Aurel Louise Zafina]
NIM   : [250403010043]
Kelas : [A]
Mata Kuliah: INF105 - Struktur Data
1. Perhatikan matriks hasil cetakan Anda untuk graf tak berarah (undirected). Pola simetri apa yang terlihat terhadap diagonal utama matriks? Mengapa pola tersebut berubah jika parameter directed=True diaktifkan?
     Jawab: Pada graf tak berarah, matriks memiliki pola simetris terhadap diagonal utama. Artinya, jika simpul 0 terhubung ke simpul 1, maka simpul 1 juga terhubung ke simpul 0. Hal ini terjadi karena hubungan kedua simpul berlaku dua arah.
     Jika directed=True, matriks tidak harus simetris karena hubungan hanya berlaku satu arah. Jadi, simpul A bisa terhubung ke B, tetapi B belum tentu terhubung ke A.
2. Jelaskan mengapa pada implementasi bfs(), perintah visited.add(neighbor) wajib dieksekusi tepat saat neighbor dimasukkan ke dalam queue (enqueue), dan bukan saat dikeluarkan (dequeue)!
    Jawab: Pada BFS, visited.add(neighbor) harus dilakukan saat simpul dimasukkan ke antrean (enqueue). Tujuannya agar simpul yang sama tidak dimasukkan berkali-kali. Jika penandaan dilakukan saat simpul dikeluarkan (dequeue), simpul yang belum ditandai bisa masuk antrean berulang kali. Hal ini membuat proses lebih lambat dan bisa menyebabkan penelusuran tidak efisien.
3. Mengapa algoritma BFS selalu menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi (unweighted shortest path), sedangkan DFS tidak menjamin hal tersebut?
    Jawab: BFS dapat menemukan jalur terpendek berdasarkan jumlah sisi karena menelusuri graf secara berurutan berdasarkan tingkat jarak. BFS akan memeriksa jalur dengan jumlah langkah lebih sedikit terlebih dahulu. Sedangkan DFS menelusuri satu jalur sampai jauh sebelum mencoba jalur lainnya. Karena itu, DFS bisa menemukan jalur yang lebih panjang terlebih dahulu dan tidak menjamin jalur terpendek.