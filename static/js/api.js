// API Base URL
const API_BASE_URL = '/api';

// Get access token from localStorage
function getAccessToken() {
    return localStorage.getItem('access_token');
}

// Make API request with authentication
async function apiRequest(endpoint, method = 'GET', data = null, requiresAuth = false) {
    const url = `${API_BASE_URL}${endpoint}`;
    const options = {
        method: method,
        headers: {
            'Content-Type': 'application/json',
        }
    };

    if (requiresAuth) {
        const token = getAccessToken();
        if (!token) {
            throw new Error('Please login to continue');
        }
        options.headers['Authorization'] = `Bearer ${token}`;
    }

    if (data && method !== 'GET') {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(url, options);
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || result.message || 'Request failed');
        }

        return result;
    } catch (error) {
        throw error;
    }
}

// User Management APIs
async function register(userData) {
    return await apiRequest('/auth/register/', 'POST', userData, false);
}

async function login(username, password) {
    return await apiRequest('/auth/login/', 'POST', { username, password }, false);
}

async function getUserProfile() {
    return await apiRequest('/auth/profile/', 'GET', null, true);
}

async function updateUserProfile(userData) {
    return await apiRequest('/auth/profile/', 'PUT', userData, true);
}

// Train Search APIs
async function searchTrains(source, destination, journey_date) {
    return await apiRequest('/search/', 'POST', { source, destination, journey_date }, false);
}

async function getSeatAvailability(routeId) {
    return await apiRequest(`/routes/${routeId}/seats/`, 'GET', null, false);
}

// Booking APIs
async function createBooking(bookingData) {
    return await apiRequest('/bookings/', 'POST', bookingData, true);
}

async function getBookingHistory() {
    return await apiRequest('/bookings/history/', 'GET', null, true);
}

async function getBookingByPNR(pnrNumber) {
    return await apiRequest(`/bookings/${pnrNumber}/`, 'GET', null, true);
}

async function cancelBookingByPNR(pnrNumber) {
    return await apiRequest(`/bookings/${pnrNumber}/cancel/`, 'PUT', null, true);
}

// Logout function
function logout() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user');
    localStorage.removeItem('selectedRouteId');
    localStorage.removeItem('selectedTrainName');
    localStorage.removeItem('selectedSource');
    localStorage.removeItem('selectedDestination');
    localStorage.removeItem('searchSource');
    localStorage.removeItem('searchDestination');
    localStorage.removeItem('searchDate');
    localStorage.removeItem('bookingPNR');
    window.location.href = '/';
}

