import type { Metadata } from 'next'
import Link from 'next/link'
import ProductDetail from './product-detail'

interface Props {
  params: {
    id: string
  }
}

export const metadata: Metadata = {
  title: 'Product Details | Catalogue',
  description: 'View product details',
}

export default function ProductPage({ params }: Props) {
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation */}
      <nav className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
          <Link href="/" className="text-2xl font-bold text-indigo-600">
            📦 Product Catalogue
          </Link>
          <div className="flex gap-4">
            <Link href="/products" className="text-indigo-600 hover:text-indigo-700">
              ← Back to Products
            </Link>
          </div>
        </div>
      </nav>

      <div className="max-w-4xl mx-auto px-4 py-8">
        <ProductDetail productId={params.id} />
      </div>
    </div>
  )
}
