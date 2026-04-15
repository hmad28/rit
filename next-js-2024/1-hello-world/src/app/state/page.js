// wajib ada ini di next versi 13 ke atas
"use client"

// state adalah sebuah cara untuk membuat data 
// dan menyimpannya dan hanya bisa di akses pada komponen tersebut aja
import React, {useState} from 'react'
import state_css from './state.module.css'

export default function StatePage() {
    const [angka, setAngka] = useState(9)
    return (
        <div className={state_css.section_state}>
            nilai angka awal adalah {angka}
            <div>
                <button className={state_css.btn_add} onClick={() => setAngka(angka+1)}>
                    Tambah Angka
                </button>
                <button className={state_css.btn_remove} onClick={() => setAngka(angka-1)}>
                    Kurang Angka
                </button>
            </div>
        </div>
    )
}