'use client'

import { useState, useEffect } from 'react'
import Image from 'next/image'
import { useCart } from '../../context/cart-context'

interface Product {
  id: number
  title: string
  price: number
  description: string
  thumbnail: string
  images: string
  category: string
  rating: number
  stock: number
  brand: string
  discount_percentage: number
}

export default function ProductDetail({ productId }: { productId: string }) {
  const [product, setProduct] = useState<Product | null>(null)
  const [loading, setLoading] = useState(true)
  const [quantity, setQuantity] = useState(1)
  const { addToCart } = useCart()

  useEffect(() => {
    const fetchProduct = async () => {
      try {
        const response = await fetch(`/api/v1/products/${productId}`)
        const data = await response.json()
        setProduct(data)

        // Track view event
        fetch('/api/v1/analytics/track', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            event_type: 'view',
            product_id: parseInt(productId),
            event_metadata: { price: data.price, title: data.title }
          })
        }).catch(console.error)

      } catch (error) {
        console.error('Error fetching product:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchProduct()
  }, [productId])

  const handleAddToCart = () => {
    if (product) {
      addToCart(product, quantity)
      // Track add_to_cart event (optional, or map to purchase for simplicity in this demo)
      // For now, we'll just track it as a potential purchase interest if needed, 
      // but the requirement says "Track product views" and "Generate sales reports".
      // Sales reports usually come from actual purchases. 
      // Since we don't have a full checkout, let's simulate a purchase event here for demonstration 
      // OR we can add a "Checkout" button in the cart. 
      // Let's keep it simple and just add to cart here.
    }
  }

  if (loading) {
    return (
      <div className="text-center py-12">
        <div className="inline-block animate-spin">⏳</div>
        <p>Loading...</p>
      </div>
    )
  }

  if (!product) {
    return <div className="text-center py-12">Product not found</div>
  }

  const discountedPrice = product.price * (1 - product.discount_percentage / 100)

  const formatPrice = (price: number) => {
    return new Intl.NumberFormat('fr-TN', {
      style: 'currency',
      currency: 'TND',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2
    }).format(price)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-indigo-50 py-12">
      <div className="max-w-6xl mx-auto px-4">
        <div className="bg-white rounded-3xl shadow-2xl overflow-hidden">
          <div className="grid md:grid-cols-2 gap-8 p-8">
            {/* Image */}
            <div className="relative">
              <div className="sticky top-8">
                <div className="relative aspect-square rounded-2xl overflow-hidden bg-gradient-to-br from-gray-100 to-gray-200 shadow-lg">
                  {product.thumbnail && (
                    <img
                      src={product.thumbnail}
                      alt={product.title}
                      className="w-full h-full object-cover hover:scale-105 transition-transform duration-500"
                    />
                  )}
                  {product.discount_percentage > 0 && (
                    <div className="absolute top-4 right-4 bg-gradient-to-r from-red-500 to-pink-500 text-white px-4 py-2 rounded-full font-bold shadow-lg">
                      -{product.discount_percentage}%
                    </div>
                  )}
                </div>
              </div>
            </div>

            {/* Details */}
            <div className="space-y-6">
              {/* Category & Brand */}
              <div className="flex items-center gap-3">
                <span className="inline-block bg-indigo-100 text-indigo-800 px-4 py-2 rounded-full text-sm font-semibold">
                  {product.category}
                </span>
                {product.brand && (
                  <span className="text-gray-600 font-medium">
                    par {product.brand}
                  </span>
                )}
              </div>

              {/* Title */}
              <h1 className="text-4xl md:text-5xl font-bold text-gray-800 leading-tight">
                {product.title}
              </h1>

              {/* Rating */}
              <div className="flex items-center gap-3">
                <div className="flex">
                  {[...Array(5)].map((_, i) => (
                    <svg
                      key={i}
                      className={`w-6 h-6 ${i < Math.floor(product.rating) ? 'text-yellow-400' : 'text-gray-300'}`}
                      fill="currentColor"
                      viewBox="0 0 20 20"
                    >
                      <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                    </svg>
                  ))}
                </div>
                <span className="text-lg font-semibold text-gray-700">{product.rating}/5</span>
              </div>

              {/* Description */}
              <p className="text-gray-600 text-lg leading-relaxed">
                {product.description}
              </p>

              {/* Price */}
              <div className="bg-gradient-to-r from-indigo-50 to-purple-50 p-6 rounded-2xl">
                <div className="flex items-center gap-4 mb-2">
                  <span className="text-5xl font-bold text-indigo-600">
                    {formatPrice(discountedPrice)}
                  </span>
                  {product.discount_percentage > 0 && (
                    <span className="text-2xl text-gray-400 line-through">
                      {formatPrice(product.price)}
                    </span>
                  )}
                </div>
                {product.discount_percentage > 0 && (
                  <p className="text-green-600 font-semibold">
                    Économisez {formatPrice(product.price - discountedPrice)}
                  </p>
                )}
              </div>

              {/* Stock */}
              <div className="flex items-center gap-3">
                {product.stock > 0 ? (
                  <>
                    <div className="w-3 h-3 bg-green-500 rounded-full animate-pulse"></div>
                    <span className="text-lg font-semibold text-green-600">
                      En stock ({product.stock} disponibles)
                    </span>
                  </>
                ) : (
                  <>
                    <div className="w-3 h-3 bg-red-500 rounded-full"></div>
                    <span className="text-lg font-semibold text-red-600">
                      Rupture de stock
                    </span>
                  </>
                )}
              </div>

              {/* Quantity & Add to Cart */}
              <div className="space-y-4">
                <div className="flex items-center gap-4">
                  <span className="text-gray-700 font-semibold">Quantité:</span>
                  <div className="flex items-center border-2 border-gray-300 rounded-xl overflow-hidden">
                    <button
                      onClick={() => setQuantity(Math.max(1, quantity - 1))}
                      className="px-6 py-3 hover:bg-gray-100 transition-colors font-bold text-xl"
                    >
                      −
                    </button>
                    <input
                      type="number"
                      value={quantity}
                      onChange={(e) => setQuantity(Math.max(1, parseInt(e.target.value) || 1))}
                      className="w-20 text-center border-l border-r border-gray-300 py-3 text-lg font-semibold"
                      min="1"
                    />
                    <button
                      onClick={() => setQuantity(quantity + 1)}
                      className="px-6 py-3 hover:bg-gray-100 transition-colors font-bold text-xl"
                    >
                      +
                    </button>
                  </div>
                </div>

                <button
                  onClick={handleAddToCart}
                  disabled={product.stock === 0}
                  className="w-full bg-gradient-to-r from-indigo-600 to-purple-600 text-white px-8 py-5 rounded-2xl hover:from-indigo-700 hover:to-purple-700 disabled:from-gray-400 disabled:to-gray-500 transition-all duration-300 font-bold text-lg shadow-xl hover:shadow-2xl hover:scale-105 transform disabled:hover:scale-100 flex items-center justify-center gap-3"
                >
                  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
                  </svg>
                  {product.stock === 0 ? 'Rupture de Stock' : 'Ajouter au Panier'}
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
