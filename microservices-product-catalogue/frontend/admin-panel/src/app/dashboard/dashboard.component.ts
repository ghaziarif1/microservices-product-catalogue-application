import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient, HttpClientModule } from '@angular/common/http';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, HttpClientModule],
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  stats: any = {
    total_events: 0,
    total_views: 0,
    total_purchases: 0,
    total_revenue: 0,
    top_products: [],
    recent_events: []
  };

  loading: boolean = true;

  // Use gateway URL
  readonly API_BASE = 'http://localhost';

  constructor(private http: HttpClient) { }

  ngOnInit() {
    this.loadDashboard();
  }

  loadDashboard() {
    this.loading = true;
    this.http.get(`${this.API_BASE}/api/v1/analytics/dashboard`).subscribe({
      next: (data: any) => {
        this.stats = data;
        this.loading = false;
      },
      error: (error) => {
        console.error('Error loading dashboard:', error);
        this.loading = false;
      }
    });
  }
}
