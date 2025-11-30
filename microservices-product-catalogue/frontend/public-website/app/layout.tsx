import type { Metadata } from 'next'
import { CartProvider } from './context/cart-context'
import Header from './header'

export const metadata: Metadata = {
  title: 'Product Catalogue',
  description: 'Browse amazing products',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        <CartProvider>
          <Header />
          {children}
        </CartProvider>
      </body>
    </html>
  )
}
