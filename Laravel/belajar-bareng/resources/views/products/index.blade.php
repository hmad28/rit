<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Document</title>
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
</head>
<body>
    <div class="container mx-auto p-4">
        <h1 class="text-2xl font-bold mb-4">Products</h1>
        <table class="min-w-full bg-white border border-gray-200">
            <thead>
                <tr>
                    <th class="py-2 px-4 border">ID</th>
                    <th class="py-2 px-4 border">Gambar Produk</th>
                    <th class="py-2 px-4 border">Nama Produk</th>
                    <th class="py-2 px-4 border">Harga Produk</th>
                    <th class="py-2 px-4 border">Deskripsi Produk</th>
                </tr>
            </thead>
            <tbody>
                @foreach ($products as $product)
                    <tr>
                        <td class="py-2 px-4 border">{{ $product->id }}</td>
                        <td class="py-2 px-4 border">
                            <img src="../images/{{ $product->image }}" alt="" class="w-16 h-16 object-cover">
                        </td>
                        <td class="py-2 px-4 border">{{ $product->name }}</td>
                        <td class="py-2 px-4 border">Rp {{ number_format($product->price, 0, ",", ".") }}</td>
                        <td class="py-2 px-4 border">
                            {{ $product->description }}
                        </td>
                    </tr>
                @endforeach
            </tbody>
        </table>
    </div>
    <script src="https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.js"></script>
</body>
</html>