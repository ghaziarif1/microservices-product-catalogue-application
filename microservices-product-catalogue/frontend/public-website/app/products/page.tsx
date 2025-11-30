import type { Metadata } from 'next'
import Link from 'next/link'
import Products from '../products-client'

export const metadata: Metadata = {
  title: 'Products | Catalogue',
  description: 'Browse all our products',
}

export default function ProductsPage() {
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation */}
      <nav className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
          <Link href="/" className="text-2xl font-bold text-indigo-600">
            📦 Product Catalogue
          </Link>
          <div className="flex gap-4">
            <button className="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700">
              Cart (0)
            </button>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold mb-8">Our Products</h1>
        <Products />
      </div>
    </div>
  )
}
