# Employee Management System

A complete data pipeline project featuring real-time employee data collection, storage, and visualization.

## 🏗️ Architecture
```
┌─────────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│   ETL       │───▶│ Database │◀───│ Backend  │◀───│ Frontend │
│  (Python)   │    │(PostgreSQL)   │ (Node.js)│    │  (Web)   │
└─────────────┘    └──────────┘    └──────────┘    └──────────┘
     │                   │                │              │
     └───────────────────┴────────────────┴──────────────┘
              Containerized with Docker & Kubernetes
```

## 📋 Features

- ✅ **Automated ETL Pipeline** - Fetches employee data from external API every 30 seconds
- ✅ **PostgreSQL Database** - Stores employee information with proper schema
- ✅ **RESTful API** - Node.js/Express backend with multiple endpoints
- ✅ **Interactive Dashboard** - Real-time data visualization with search functionality
- ✅ **Statistics** - Live metrics (total employees, average salary, departments)
- ✅ **Docker Compose** - Easy local development and testing
- ✅ **Kubernetes** - Production-ready container orchestration

## 🛠️ Tech Stack

### Backend
- **Database**: PostgreSQL 15
- **ETL**: Python 3.9 + psycopg2 + requests
- **API**: Node.js 18 + Express + pg
- **Frontend**: HTML5 + CSS3 + JavaScript (Vanilla)

### DevOps
- **Containerization**: Docker
- **Orchestration**: Kubernetes (K3s)
- **Registry**: Local Docker Registry

## 📁 Project Structure
```
myproject/
├── database/           # PostgreSQL database
│   ├── Dockerfile
│   └── init.sql       # Database schema and seed data
├── etl/               # ETL pipeline
│   ├── Dockerfile
│   ├── etl.py         # Data extraction script
│   └── requirements.txt
├── backend/           # REST API
│   ├── Dockerfile
│   ├── server.js      # Express server
│   └── package.json
├── frontend/          # Web interface
│   ├── Dockerfile
│   └── index.html     # Single-page application
├── kubernetes/        # K8s deployment configs
│   ├── namespace.yaml
│   ├── postgres-deployment.yaml
│   ├── etl-deployment.yaml
│   ├── backend-deployment.yaml
│   └── frontend-deployment.yaml
├── scripts/           # Management scripts
├── docker-compose.yml # Docker Compose configuration
└── README.md
```

## 🚀 Quick Start

### Option 1: Docker Compose (Recommended for Development)
```bash
# Clone the repository
git clone <your-repo-url>
cd myproject

# Start all services
docker compose up -d

# Check status
docker compose ps

# Access the application
# Frontend: http://localhost:8080
# Backend:  http://localhost:3000/api/employees
```

### Option 2: Kubernetes (Production-Ready)
```bash
# Prerequisites
# - Kubernetes cluster (K3s, minikube, etc.)
# - kubectl configured

# Deploy to Kubernetes
./deploy-to-k8s.sh

# Check deployment
kubectl get pods -n employee-system
kubectl get services -n employee-system

# Access the application
# Frontend: http://<your-ip>:30000
# Backend:  http://<your-ip>:30001/api/employees
```

## 🔌 API Endpoints

### Health Check
```
GET /health
```

### Get All Employees
```
GET /api/employees
Response: { success: true, count: 100, data: [...] }
```

### Get Statistics
```
GET /api/stats
Response: { 
  success: true, 
  stats: {
    total_employees: 50,
    total_departments: 6,
    avg_salary: 85000.00,
    max_salary: 150000.00,
    min_salary: 50000.00
  }
}
```

### Department Statistics
```
GET /api/stats/departments
Response: { success: true, data: [...] }
```

### Search Employees
```
GET /api/employees/search?query=john
Response: { success: true, count: 5, data: [...] }
```

## 📊 Database Schema
```sql
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    employee_id VARCHAR(20) UNIQUE NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    department VARCHAR(100),
    position VARCHAR(100),
    salary DECIMAL(10, 2),
    hire_date DATE,
    country VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🔧 Management Commands

### Docker Compose
```bash
# Start services
docker compose up -d

# Stop services
docker compose stop

# View logs
docker compose logs -f

# Restart a service
docker compose restart backend

# Remove everything
docker compose down -v
```

### Kubernetes
```bash
# View all resources
kubectl get all -n employee-system

# View pods
kubectl get pods -n employee-system

# View logs
kubectl logs <pod-name> -n employee-system

# Restart deployment
kubectl rollout restart deployment/backend -n employee-system

# Delete everything
kubectl delete namespace employee-system
```

### Database Operations
```bash
# Enter database
docker exec -it myproject-postgres psql -U myuser -d mydb

# Or for Kubernetes
kubectl exec -it <postgres-pod> -n employee-system -- psql -U myuser -d mydb

# Common SQL commands
SELECT COUNT(*) FROM employees;
SELECT * FROM employees ORDER BY created_at DESC LIMIT 10;
```

## 🎯 Features in Detail

### ETL Pipeline
- Fetches random employee data from [Random User API](https://randomuser.me/)
- Runs every 30 seconds
- Generates realistic employee information:
  - Random departments (Engineering, Marketing, Sales, HR, Finance, Operations)
  - Random positions and salaries
  - Real names and emails
  - Geographic diversity

### Frontend Dashboard
- Real-time statistics cards
- Searchable employee table
- Auto-refresh every 10 seconds
- Color-coded departments
- Responsive design
- Clean and modern UI

### High Availability (Kubernetes)
- 2 replicas for Backend (load balanced)
- 2 replicas for Frontend (load balanced)
- Persistent storage for Database
- Automatic pod restart on failure
- Health checks and readiness probes

## 🐛 Troubleshooting

### Frontend shows "Unable to connect"
```bash
# Check if backend is running
curl http://localhost:3000/health

# Check backend logs
docker compose logs backend
```

### Database connection errors
```bash
# Verify database is running
docker-compose ps postgres

# Check database logs
docker compose logs postgres

# Test database connection
docker exec -it myproject-postgres psql -U myuser -d mydb -c "SELECT 1;"
```

### Kubernetes pods not starting
```bash
# Check pod status
kubectl get pods -n employee-system

# View pod details
kubectl describe pod <pod-name> -n employee-system

# Check logs
kubectl logs <pod-name> -n employee-system
```

## 📈 Future Enhancements

- [ ] Add CRUD operations (Create, Update, Delete employees)
- [ ] Implement authentication and authorization
- [ ] Add data visualization charts (salary distribution, department breakdown)
- [ ] Export functionality (CSV, Excel)
- [ ] Advanced filtering and sorting
- [ ] Pagination for large datasets
- [ ] Docker Hub integration
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Monitoring and alerting (Prometheus/Grafana)

## 📝 License

MIT License

## 👤 Author

**yyw1503-wq**
- GitHub: [yyw1503-wq](https://github.com/yyw1503-wq)

## 🙏 Acknowledgments

- [Random User API](https://randomuser.me/) for employee data
- PostgreSQL, Node.js, and Docker communities
