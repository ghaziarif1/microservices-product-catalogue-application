#!/bin/bash

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Microservices Product Catalogue Setup${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Docker is not installed. Please install Docker first.${NC}"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}Docker Compose is not installed. Please install Docker Compose first.${NC}"
    exit 1
fi

echo -e "${YELLOW}Checking Docker and Docker Compose versions...${NC}"
docker --version
docker-compose --version
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo -e "${YELLOW}Creating .env file from .env.example...${NC}"
    cp .env.example .env
    echo -e "${GREEN}.env file created${NC}"
    echo ""
else
    echo -e "${GREEN}.env file already exists${NC}"
    echo ""
fi

# Stop existing containers if they exist
echo -e "${YELLOW}Stopping any existing containers...${NC}"
docker-compose down 2>/dev/null || true
echo ""

# Build images
echo -e "${YELLOW}Building Docker images (this may take a few minutes)...${NC}"
docker-compose build --pull
if [ $? -ne 0 ]; then
    echo -e "${RED}Build failed!${NC}"
    exit 1
fi
echo -e "${GREEN}Build completed successfully${NC}"
echo ""

# Start services
echo -e "${YELLOW}Starting services...${NC}"
docker-compose up -d
if [ $? -ne 0 ]; then
    echo -e "${RED}Failed to start services!${NC}"
    exit 1
fi
echo -e "${GREEN}Services started${NC}"
echo ""

# Wait for services to be healthy
echo -e "${YELLOW}Waiting for services to become healthy...${NC}"
sleep 10

# Check service status
echo ""
echo -e "${YELLOW}Checking service status...${NC}"
docker-compose ps
echo ""

# Show endpoints
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Setup Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${GREEN}Access your applications:${NC}"
echo -e "  ${YELLOW}API Gateway:${NC} http://localhost"
echo -e "  ${YELLOW}Public Website:${NC} http://localhost:3000"
echo -e "  ${YELLOW}Admin Panel:${NC} http://localhost:4200"
echo ""
echo -e "${GREEN}API Documentation:${NC}"
echo -e "  ${YELLOW}Product Service:${NC} http://localhost:8001/api/v1/docs"
echo -e "  ${YELLOW}Analytics Service:${NC} http://localhost:8003/api/v1/docs"
echo ""

# Seed database
read -p "Do you want to seed initial data from DummyJSON? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}Seeding products from DummyJSON...${NC}"
    curl -X POST http://localhost:8001/api/v1/products/seed
    echo ""
    echo -e "${GREEN}Products seeded successfully${NC}"
    echo ""
fi

# Next steps
echo -e "${GREEN}Next steps:${NC}"
echo -e "  1. Open http://localhost:3000 in your browser"
echo -e "  2. Browse products and explore the application"
echo -e "  3. Visit http://localhost:4200 for the admin panel"
echo ""

echo -e "${GREEN}Useful commands:${NC}"
echo -e "  ${YELLOW}View logs:${NC} docker-compose logs -f"
echo -e "  ${YELLOW}Stop services:${NC} docker-compose down"
echo -e "  ${YELLOW}Restart services:${NC} docker-compose restart"
echo ""

echo -e "${GREEN}For more information, see README.md and DEPLOYMENT.md${NC}"
echo ""
