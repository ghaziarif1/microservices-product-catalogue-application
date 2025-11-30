import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient, HttpClientModule } from '@angular/common/http';

@Component({
  selector: 'app-products',
  standalone: true,
  imports: [CommonModule, FormsModule, HttpClientModule],
  templateUrl: './products.component.html',
  styleUrls: ['./products.component.css']
})
export class ProductsComponent implements OnInit {
  products: any[] = [];
  loading: boolean = false;
  showForm: boolean = false;
  editingId: number | null = null;

  formData = {
    title: '',
    description: '',
    price: 0,
    discount_percentage: 0,
    rating: 0,
    stock: 0,
    brand: '',
    category: '',
    thumbnail: ''
  };

  // Use gateway URL so frontend calls go through nginx (port 80)
  readonly API_BASE = 'http://localhost';

  constructor(private http: HttpClient) { }

  ngOnInit() {
    this.loadProducts();
  }

  loadProducts() {
    this.loading = true;
    this.http.get(`${this.API_BASE}/api/v1/products`).subscribe({
      next: (data: any) => {
        this.products = data;
        this.loading = false;
      },
      error: (error) => {
        console.error('Error loading products:', error);
        this.loading = false;
      }
    });
  }

  openForm(product?: any) {
    if (product) {
      this.editingId = product.id;
      this.formData = { ...product };
    } else {
      this.editingId = null;
      this.resetForm();
    }
    this.showForm = true;
  }

  closeForm() {
    this.showForm = false;
    this.editingId = null;
    this.resetForm();
  }

  resetForm() {
    this.formData = {
      title: '',
      description: '',
      price: 0,
      discount_percentage: 0,
      rating: 0,
      stock: 0,
      brand: '',
      category: '',
      thumbnail: ''
    };
  }

  saveProduct() {
    console.log('Saving product:', this.formData);
    console.log('Editing ID:', this.editingId);

    if (this.editingId) {
      // Update existing product
      this.http.put(`${this.API_BASE}/api/v1/products/${this.editingId}`, this.formData).subscribe({
        next: () => {
          console.log('Product updated successfully');
          this.loadProducts();
          this.closeForm();
        },
        error: (error: any) => {
          console.error('Error updating product:', error);
          alert('Erreur lors de la mise à jour du produit: ' + (error.error?.detail || error.message));
        }
      });
    } else {
      // Create new product
      console.log('Creating new product with data:', this.formData);
      this.http.post(`${this.API_BASE}/api/v1/products`, this.formData).subscribe({
        next: (response) => {
          console.log('Product created successfully:', response);
          this.loadProducts();
          this.closeForm();
        },
        error: (error: any) => {
          console.error('Error creating product:', error);
          console.error('Error details:', error.error);
          alert('Erreur lors de la création du produit: ' + (error.error?.detail || error.message));
        }
      });
    }
  }

  deleteProduct(id: number) {
    if (confirm('Êtes-vous sûr de vouloir supprimer ce produit?')) {
      this.http.delete(`${this.API_BASE}/api/v1/products/${id}`).subscribe({
        next: () => {
          console.log('Product deleted successfully');
          this.loadProducts();
        },
        error: (error: any) => {
          console.error('Error deleting product:', error);
          alert('Erreur lors de la suppression du produit');
        }
      });
    }
  }

  formatPrice(price: number): string {
    return new Intl.NumberFormat('fr-TN', {
      style: 'currency',
      currency: 'TND',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2
    }).format(price);
  }
}
