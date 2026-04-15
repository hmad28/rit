const products = [
    {
        id: 1,
        image: "./Assets/pongo-725.webp",
        name: 'Axioo Pongo 725 Core i7-12650H/16GB/512GB/RTX 2050/FHD IPS 144Hz - Windows 11',
        sku: 3341260255,
        rating: 4,
        price: 10249000,
        estimate: 'Siap dikirim 2-5 hari',
        information: 'Dijual dan dikirim oleh Messi, Argentina',
        warranty: '3 Years Local Official Distributor Warranty'
    },
    {
        id: 2,
        image: "./Assets/pongo-750.webp",
        name: 'Axioo Pongo 750 Core i7-13620H/16GB/512GB/RTX 4050/FHD IPS 144Hz - Windows 11',
        sku: 3341260256,
        rating: 4,
        price: 14249000,
        estimate: 'Siap dikirim 2-5 hari',
        information: 'Dijual dan dikirim oleh Messi, Argentina',
        warranty: '3 Years Local Official Distributor Warranty'
    },
    {
        id: 3,
        image: "./Assets/pongo-760.webp",
        name: 'Axioo Pongo 760 v2 Intel Core i7-13620H/16GB/512GB/RTX 4060/FHD IPS 100% Colour Gamud 144Hz - Windows 11',
        sku: 3341260257,
        rating: 4,
        price: 16249000,
        estimate: 'Siap dikirim 2-5 hari',
        information: 'Dijual dan dikirim oleh Messi, Argentina',
        warranty: '3 Years Local Official Distributor Warranty'
    }
]

const cart = []

const get_produk_element = document.getElementById("produk");

products.forEach(item => {
    const set_produk_element = document.createElement('div');
    set_produk_element.classList.add('col-lg-4', 'col-md-6' ,'col-12');

    set_produk_element.innerHTML = [`
        <div class="card border-0">
                <div class="card-body">
                    <img src="${item.image}" alt="" class="card-img-top">
                    <h5 class="card-title">${item.name}</h5>
                    <span class="text-secondary">3341260255</span>
                    <span class="mx-3">|</span>
                    <i class="fa-solid fa-star text-warning"></i>
                    <i class="fa-solid fa-star text-warning"></i>
                    <i class="fa-solid fa-star text-warning"></i>
                    <i class="fa-solid fa-star text-warning"></i>
                    <i class="fa-regular fa-star text-warning"></i>
                    <hr>
                    <div class="row align-items-center">
                        <div class="col-4">Harga</div>
                        <div class="col-8">
                            <div class="fs-2 text-primary">Rp.${item.price}</div>
                            <small class="text-muted">Harga Sudah Termasuk PPN</small>
                        </div>
                    </div>
                    <div class="row mt-4">
                        <div class="col-4">Estimasi</div>
                        <div class="col-8">${item.estimate}</div>
                    </div>
                    <div class="row align-items-center mt-4">
                        <div class="col-4">Jumlah</div>
                        <div class="col-8">
                            <div class="input-group">
                                <button class="btn btn-primary">-</button>
                                <input type="text" name="quantity" value="1" class="form-control">
                                <button class="btn btn-primary">+</button>
                            </div>
                        </div>
                    </div>
                    <div class="row align-items-center mt-4">
                        <div class="col-4">Informasi</div>
                        <div class="col-8">${item.information}</div>
                    </div>
                    <div class="row align-items-center mt-4">
                        <div class="col-4">Garansi</div>
                        <div class="col-8">${item.warranty}</div>
                    </div>
                    <div class="row">
                        <div class="col-12 d-flex justify-content-center gap-2 my-4">
                            <button class="btn btn-outline-primary btn-lg">Chat</button>
                            <button class="btn btn-primary btn-lg" onclick="addToCart(${item.id})">Add to Cart</button>
                            <button class="btn btn-warning btn-lg">Buy</button>
                        </div>
                    </div>
                </div>
            </div>
    `

]
    get_produk_element.appendChild(set_produk_element);
})

function addToCart(product_id){
    const data = products.find(p => p.id === product_id);
    const cartItem = cart.find(c => c.id == product_id)

    if(cartItem){
        cartItem.quantity++;
        cartItem.total = cartItem.quantity * cartItem.price;
    } else {
        //jika blm ada di keranjang maka dimasukkan ke keranjang belanja
        cart.push({
            id: data.id,
            name: data.name,
            price: data.price,
            quantity: 1,
            total: data.price
        })
    }

}