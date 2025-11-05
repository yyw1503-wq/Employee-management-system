const express = require('express');
const { Pool } = require('pg');
const cors = require('cors');

const app = express();
const PORT = 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Database connection pool
const pool = new Pool({
    host: process.env.DB_HOST || 'postgres',
    database: process.env.DB_NAME || 'mydb',
    user: process.env.DB_USER || 'myuser',
    password: process.env.DB_PASSWORD || 'mypassword',
    port: 5432,
    max: 20,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 2000,
});

// Health check
app.get('/health', (req, res) => {
    res.json({ 
        status: 'ok',
        timestamp: new Date().toISOString()
    });
});

// Get all employees
app.get('/api/employees', async (req, res) => {
    try {
        const result = await pool.query(`
            SELECT 
                id, 
                employee_id, 
                first_name, 
                last_name, 
                email, 
                department, 
                position, 
                salary, 
                hire_date, 
                country,
                created_at
            FROM employees 
            ORDER BY created_at DESC 
            LIMIT 100
        `);
        
        res.json({
            success: true,
            count: result.rows.length,
            data: result.rows
        });
    } catch (err) {
        console.error('Database query error:', err);
        res.status(500).json({ 
            success: false,
            error: err.message 
        });
    }
});

// Get statistics
app.get('/api/stats', async (req, res) => {
    try {
        const result = await pool.query(`
            SELECT 
                COUNT(*) as total_employees,
                COUNT(DISTINCT department) as total_departments,
                ROUND(AVG(salary)::numeric, 2) as avg_salary,
                MAX(salary) as max_salary,
                MIN(salary) as min_salary
            FROM employees
        `);
        
        res.json({
            success: true,
            stats: result.rows[0]
        });
    } catch (err) {
        console.error('Database query error:', err);
        res.status(500).json({ 
            success: false,
            error: err.message 
        });
    }
});

// Statistics by department
app.get('/api/stats/departments', async (req, res) => {
    try {
        const result = await pool.query(`
            SELECT 
                department,
                COUNT(*) as employee_count,
                ROUND(AVG(salary)::numeric, 2) as avg_salary
            FROM employees
            GROUP BY department
            ORDER BY employee_count DESC
        `);
        
        res.json({
            success: true,
            data: result.rows
        });
    } catch (err) {
        console.error('Database query error:', err);
        res.status(500).json({ 
            success: false,
            error: err.message 
        });
    }
});

// Search employees
app.get('/api/employees/search', async (req, res) => {
    try {
        const { query } = req.query;
        
        if (!query) {
            return res.status(400).json({
                success: false,
                error: 'Search query is required'
            });
        }
        
        const result = await pool.query(`
            SELECT * FROM employees
            WHERE 
                first_name ILIKE $1 OR 
                last_name ILIKE $1 OR 
                email ILIKE $1 OR 
                department ILIKE $1 OR
                position ILIKE $1
            ORDER BY created_at DESC
            LIMIT 50
        `, [`%${query}%`]);
        
        res.json({
            success: true,
            count: result.rows.length,
            data: result.rows
        });
    } catch (err) {
        console.error('Database query error:', err);
        res.status(500).json({ 
            success: false,
            error: err.message 
        });
    }
});

// Start the server
app.listen(PORT, '0.0.0.0', () => {
    console.log(`Backend server running on port ${PORT}`);
    console.log(`Health check: http://localhost:${PORT}/health`);
    console.log(`API endpoints:`);
    console.log(`  GET /api/employees - Get all employees`);
    console.log(`  GET /api/stats - Get statistics`);
    console.log(`  GET /api/stats/departments - Get department statistics`);
    console.log(`  GET /api/employees/search?query=xxx - Search employees`);
});

// Graceful closing
process.on('SIGTERM', () => {
    console.log('SIGTERM received, closing server...');
    pool.end(() => {
        console.log('Database pool closed');
        process.exit(0);
    });
});
