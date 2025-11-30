'use client'

import Link from 'next/link'
import { useCart } from './context/cart-context'

export default function Header() {
    const { count } = useCart()

    return (
        <header className="bg-white shadow-sm sticky top-0 z-50">
            <div className="container mx-auto px-4 py-4 flex justify-between items-center">
                <Link href="/" className="text-2xl font-bold text-indigo-600">
                    Store
                </Link>

                <nav className="flex items-center gap-6">
                    <Link href="/products" className="text-gray-600 hover:text-indigo-600">
                        Products
                    </Link>
                    <div className="relative">
                        <span className="text-2xl">🛒</span>
                        {count > 0 && (
                            <span className="absolute -top-2 -right-2 bg-red-500 text-white text-xs font-bold rounded-full h-5 w-5 flex items-center justify-center">
                                {count}
                            </span>
                        )}
                    </div>
                </nav>
            </div>
        </header>
    )
}
