const products1 = [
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
]

const products2 = [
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
]

const products3 = [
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

products1.forEach(item => {
    const set_produk_element = document.createElement('div');
    set_produk_element.classList.add('col-lg-4', 'col-md-6' ,'col-12');

    set_produk_element.innerHTML = [`
        <div class="card border-0">
                <div class="card-body">
                    <img src="./Assets/pongo-725.webp" alt="" class="card-img-top">
                    <h5 class="card-title">Axioo Pongo 725 Core i7-12650H/16GB/512GB/RTX 2050/FHD IPS 144Hz - Windows 11</h5>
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
                            <div class="fs-2 text-primary">Rp10.249.000</div>
                            <small class="text-muted">Harga Sudah Termasuk PPN</small>
                        </div>
                    </div>
                    <div class="row mt-4">
                        <div class="col-4">Estimasi</div>
                        <div class="col-8">Siap dikirim 2-5 hari</div>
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
                        <div class="col-8">Dijual dan dikirim oleh Messi, Argentina</div>
                    </div>
                    <div class="row align-items-center mt-4">
                        <div class="col-4">Garansi</div>
                        <div class="col-8">3 Years Local Official Distributor Warranty</div>
                    </div>
                </div>
            </div>
    `

]
    get_produk_element.appendChild(set_produk_element);
})

products2.forEach(item => {
    const set_produk_element = document.createElement('div');
    set_produk_element.classList.add('col-lg-4', 'col-md-6' ,'col-12');

    set_produk_element.innerHTML = [
    `
    <div class="card border-0">
                <div class="card-body">
                    <img src="./Assets/pongo-750.webp" alt="" class="card-img-top">
                    <h5 class="card-title">Axioo Pongo 750 Core i7-13620H/16GB/512GB/RTX 4050/FHD IPS 144Hz - Windows 11</h5>
                    <span class="text-secondary">3341260256</span>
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
                            <div class="fs-2 text-primary">Rp14.249.000</div>
                            <small class="text-muted">Harga Sudah Termasuk PPN</small>
                        </div>
                    </div>
                    <div class="row mt-4">
                        <div class="col-4">Estimasi</div>
                        <div class="col-8">Siap dikirim 2-5 hari</div>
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
                        <div class="col-8">Dijual dan dikirim oleh Messi, Argentina</div>
                    </div>
                    <div class="row align-items-center mt-4">
                        <div class="col-4">Garansi</div>
                        <div class="col-8">3 Years Local Official Distributor Warranty</div>
                    </div>
                </div>
            </div>
    `,

]
    get_produk_element.appendChild(set_produk_element);
})

products3.forEach(item => {
    const set_produk_element = document.createElement('div');
    set_produk_element.classList.add('col-lg-4', 'col-md-6' ,'col-12');

    set_produk_element.innerHTML = [
    `
    <div class="card border-0">
                <div class="card-body">
                    <img src="./Assets/pongo-760.webp" alt="" class="card-img-top">
                    <h5 class="card-title">Axioo Pongo 760 v2 Intel Core i7-13620H/16GB/512GB/RTX 4060/FHD IPS 100% Colour Gamud 144Hz - Windows 11</h5>
                    <span class="text-secondary">3341260257</span>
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
                            <div class="fs-2 text-primary">Rp16.249.000</div>
                            <small class="text-muted">Harga Sudah Termasuk PPN</small>
                        </div>
                    </div>
                    <div class="row mt-4">
                        <div class="col-4">Estimasi</div>
                        <div class="col-8">Siap dikirim 2-5 hari</div>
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
                        <div class="col-8">Dijual dan dikirim oleh Messi, Argentina</div>
                    </div>
                    <div class="row align-items-center mt-4">
                        <div class="col-4">Garansi</div>
                        <div class="col-8">3 Years Local Official Distributor Warranty</div>
                    </div>
                </div>
            </div>
    `

]
    get_produk_element.appendChild(set_produk_element);
})