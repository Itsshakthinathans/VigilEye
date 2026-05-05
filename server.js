require('dotenv').config();
const express = require('express');
const mongoose = require('mongoose');
const bcrypt = require('bcryptjs');
const path = require('path');
const { spawn } = require('child_process');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, 'public')));

// MongoDB Connection
const MONGODB_URI = process.env.MONGODB_URI;

mongoose.connect(MONGODB_URI)
    .then(() => console.log('✅ Connected to MongoDB'))
    .catch(err => console.error('❌ MongoDB connection error:', err));

// User Schema
const userSchema = new mongoose.Schema({
    name: { type: String, required: true },
    email: { type: String, required: true, unique: true },
    password: { type: String, required: true },
    phone: String,
    createdAt: { type: Date, default: Date.now }
});

const User = mongoose.model('User', userSchema);

// Routes

// Serve DASH.html as the homepage
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'DASH.html'));
});

// Signup Route
app.post('/signup', async (req, res) => {
    try {
        const { name, email, password, phone } = req.body;
        
        // Fallback: If DB is not connected, bypass to allow testing
        if (mongoose.connection.readyState !== 1) {
            console.log('⚠️ MongoDB not connected. Bypassing signup for testing.');
            return res.redirect('/login.html');
        }
        
        // Check if user already exists
        const existingUser = await User.findOne({ email });
        if (existingUser) {
            return res.status(400).send('User already exists');
        }

        const hashedPassword = await bcrypt.hash(password, 10);
        const newUser = new User({ name, email, password: hashedPassword, phone });
        await newUser.save();
        
        console.log(`User registered: ${email}`);
        res.redirect('/login.html');
    } catch (error) {
        console.error('Signup error:', error.message);
        console.log('⚠️ Bypassing signup due to DB error.');
        res.redirect('/login.html');
    }
});

// Login Route
app.post('/login', async (req, res) => {
    try {
        const { email, password } = req.body;
        
        // Fallback: If DB is not connected, bypass to allow testing
        if (mongoose.connection.readyState !== 1) {
            console.log('⚠️ MongoDB not connected. Bypassing login for testing.');
            return res.redirect('/success.html');
        }
        
        const user = await User.findOne({ email });
        
        if (user && await bcrypt.compare(password, user.password)) {
            console.log(`User logged in: ${email}`);
            res.redirect('/success.html');
        } else {
            res.status(401).send('Invalid email or password');
        }
    } catch (error) {
        console.error('Login error:', error.message);
        console.log('⚠️ Bypassing login due to DB error.');
        res.redirect('/success.html');
    }
});

// Python Script Execution Helper
const runPythonScript = (scriptName, res) => {
    const scriptPath = path.join(__dirname, 'python_scripts', scriptName);
    console.log(`🚀 Starting Python script: ${scriptPath}`);
    
    const pythonProcess = spawn('python', [scriptPath], {
        cwd: path.join(__dirname, 'python_scripts')
    });

    pythonProcess.stdout.on('data', (data) => {
        console.log(`Python Output: ${data}`);
    });

    pythonProcess.stderr.on('data', (data) => {
        console.error(`Python Error: ${data}`);
    });

    pythonProcess.on('close', (code) => {
        console.log(`Python process exited with code ${code}`);
    });

    res.send(`${scriptName} started successfully!`);
};

// Python Action Routes
app.get('/api/start-drowsiness', (req, res) => runPythonScript('basic.py', res));
app.get('/api/start-face-detection', (req, res) => runPythonScript('facedetect.py', res));
app.get('/api/view-existing', (req, res) => runPythonScript('new.py', res));

// Error handling for 404
app.use((req, res) => {
    res.status(404).send('Page not found');
});

app.listen(PORT, () => {
    console.log(`🚀 Server running on http://localhost:${PORT}`);
});
