import { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Grid,
  Typography,
  CircularProgress,
  Button,
} from '@mui/material';
import {
  People as PeopleIcon,
  Work as WorkIcon,
  CheckCircle as CheckCircleIcon,
  TrendingUp as TrendingUpIcon,
} from '@mui/icons-material';
import { toast } from 'react-toastify';
import { candidatesAPI, demandsAPI, matchingAPI } from '../api/services';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export default function Dashboard() {
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    totalCandidates: 0,
    benchCandidates: 0,
    totalDemands: 0,
    openDemands: 0,
    totalMatches: 0,
  });

  const [matchData, setMatchData] = useState([]);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      
      const [candidatesRes, benchRes, demandsRes, openDemandsRes, matchesRes] = await Promise.all([
        candidatesAPI.getAll(),
        candidatesAPI.getBench(),
        demandsAPI.getAll(),
        demandsAPI.getOpen(),
        matchingAPI.getAll(0, 1000),
      ]);

      setStats({
        totalCandidates: candidatesRes.data.length,
        benchCandidates: benchRes.data.length,
        totalDemands: demandsRes.data.length,
        openDemands: openDemandsRes.data.length,
        totalMatches: matchesRes.data.length,
      });

      // Process match data for charts
      const scoreDistribution = processMatchScores(matchesRes.data);
      setMatchData(scoreDistribution);

    } catch (error) {
      toast.error('Failed to load dashboard data');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const processMatchScores = (matches) => {
    const ranges = [
      { name: '0-3', min: 0, max: 3, count: 0 },
      { name: '3-5', min: 3, max: 5, count: 0 },
      { name: '5-7', min: 5, max: 7, count: 0 },
      { name: '7-9', min: 7, max: 9, count: 0 },
      { name: '9-10', min: 9, max: 10, count: 0 },
    ];

    matches.forEach((match) => {
      const score = match.match_score;
      const range = ranges.find((r) => score >= r.min && score < r.max);
      if (range) range.count++;
    });

    return ranges;
  };

  const StatCard = ({ title, value, icon, color, subtitle }) => (
    <Card sx={{ height: '100%' }}>
      <CardContent>
        <Box display="flex" justifyContent="space-between" alignItems="center">
          <Box>
            <Typography color="textSecondary" gutterBottom variant="overline">
              {title}
            </Typography>
            <Typography variant="h3" component="div">
              {value}
            </Typography>
            {subtitle && (
              <Typography color="textSecondary" variant="body2" mt={1}>
                {subtitle}
              </Typography>
            )}
          </Box>
          <Box
            sx={{
              backgroundColor: color,
              borderRadius: 2,
              p: 2,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
            }}
          >
            {icon}
          </Box>
        </Box>
      </CardContent>
    </Card>
  );

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="400px">
        <CircularProgress />
      </Box>
    );
  }

  const COLORS = ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF'];

  return (
    <Box>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4" component="h1">
          Dashboard
        </Typography>
        <Button
          variant="contained"
          color="primary"
          startIcon={<TrendingUpIcon />}
          onClick={() => window.location.href = '/matches'}
        >
          View All Matches
        </Button>
      </Box>

      <Grid container spacing={3} mb={3}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Candidates"
            value={stats.totalCandidates}
            subtitle={`${stats.benchCandidates} on bench`}
            icon={<PeopleIcon sx={{ fontSize: 40, color: 'white' }} />}
            color="#1976d2"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Bench Candidates"
            value={stats.benchCandidates}
            subtitle="Available for assignment"
            icon={<PeopleIcon sx={{ fontSize: 40, color: 'white' }} />}
            color="#2e7d32"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Demands"
            value={stats.totalDemands}
            subtitle={`${stats.openDemands} open`}
            icon={<WorkIcon sx={{ fontSize: 40, color: 'white' }} />}
            color="#ed6c02"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Matches"
            value={stats.totalMatches}
            subtitle="AI-generated matches"
            icon={<CheckCircleIcon sx={{ fontSize: 40, color: 'white' }} />}
            color="#9c27b0"
          />
        </Grid>
      </Grid>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Match Score Distribution
              </Typography>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={matchData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="count" fill="#8884d8" />
                </BarChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                System Overview
              </Typography>
              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  <Pie
                    data={[
                      { name: 'Bench Candidates', value: stats.benchCandidates },
                      { name: 'Open Demands', value: stats.openDemands },
                    ]}
                    cx="50%"
                    cy="50%"
                    labelLine={false}
                    label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                    outerRadius={80}
                    fill="#8884d8"
                    dataKey="value"
                  >
                    {[0, 1].map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
}

