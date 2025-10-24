import { useState, useEffect } from 'react';
import {
  Box,
  Button,
  Card,
  CardContent,
  TextField,
  Typography,
  Alert,
  AlertTitle,
  CircularProgress,
  Grid,
  Divider,
} from '@mui/material';
import { Save as SaveIcon, Info as InfoIcon } from '@mui/icons-material';
import { toast } from 'react-toastify';
import axios from 'axios';

export default function Settings() {
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [settings, setSettings] = useState({
    google_sheet_url: '',
    match_threshold: 6.0,
  });

  useEffect(() => {
    loadSettings();
  }, []);

  const loadSettings = async () => {
    try {
      setLoading(true);
      const response = await axios.get('http://localhost:8000/api/settings/');
      setSettings({
        google_sheet_url: response.data.google_sheet_url || '',
        match_threshold: response.data.match_threshold || 6.0,
      });
    } catch (error) {
      console.error('Error loading settings:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSave = async () => {
    try {
      setSaving(true);
      await axios.put('http://localhost:8000/api/settings/', settings);
      toast.success('Settings saved successfully!');
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to save settings');
      console.error(error);
    } finally {
      setSaving(false);
    }
  };

  const handleChange = (field, value) => {
    setSettings({ ...settings, [field]: value });
  };

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="400px">
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Typography variant="h4" component="h1" gutterBottom>
        Settings
      </Typography>

      <Alert severity="info" sx={{ mb: 3 }}>
        <AlertTitle>Google Sheets Configuration</AlertTitle>
        This application uses a <strong>single Google Sheet</strong> with multiple tabs:
        <ul style={{ marginTop: '10px', marginBottom: 0 }}>
          <li><strong>Bench</strong> tab - Contains candidate data</li>
          <li><strong>Demand</strong> tab - Contains job demands</li>
          <li><strong>Output</strong> tab - AI matching results (auto-generated)</li>
        </ul>
      </Alert>

      <Grid container spacing={3}>
        {/* Google Sheet URL */}
        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" mb={2}>
                <InfoIcon color="primary" sx={{ mr: 1 }} />
                <Typography variant="h6">Google Sheet URL</Typography>
              </Box>

              <Typography variant="body2" color="textSecondary" paragraph>
                <strong>Required Sheet Structure:</strong>
              </Typography>

              <Box mb={3}>
                <Typography variant="subtitle2" gutterBottom>
                  <strong>Bench Tab Columns:</strong>
                </Typography>
                <Typography variant="body2" color="textSecondary" sx={{ mb: 2, fontFamily: 'monospace', fontSize: '0.85rem' }}>
                  Name | Work_Profile | Specialization | Discipline | Grade | Location | CV Link
                </Typography>

                <Typography variant="subtitle2" gutterBottom>
                  <strong>Demand Tab Columns:</strong>
                </Typography>
                <Typography variant="body2" color="textSecondary" sx={{ mb: 3, fontFamily: 'monospace', fontSize: '0.85rem' }}>
                  Id | Confidence_level | Work_Profile | Specialization | Discipline | Grades | Risk_status | 
                  Location | Requirements | Comment | Technical_skills | Non_technical_skills | English_Level | Practice
                </Typography>

                <TextField
                  fullWidth
                  label="Google Sheet URL"
                  placeholder="https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit"
                  value={settings.google_sheet_url}
                  onChange={(e) => handleChange('google_sheet_url', e.target.value)}
                  variant="outlined"
                  helperText="Paste the URL of your Google Sheet (must have Bench and Demand tabs)"
                  multiline
                  rows={2}
                />
              </Box>

              <Alert severity="warning" sx={{ mt: 2 }}>
                <AlertTitle>Important</AlertTitle>
                <ul style={{ marginTop: '5px', marginBottom: 0, paddingLeft: '20px' }}>
                  <li>Make sure your sheet has tabs named exactly: <strong>Bench</strong>, <strong>Demand</strong>, and <strong>Output</strong></li>
                  <li>Share the sheet with your service account email (from credentials.json)</li>
                  <li>Give <strong>Editor</strong> permission (needed to write to Output tab)</li>
                  <li>CV Link column should contain direct links to CV files (PDF, Google Drive, or Google Docs)</li>
                </ul>
              </Alert>
            </CardContent>
          </Card>
        </Grid>

        {/* Matching Settings */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Matching Settings
              </Typography>

              <TextField
                fullWidth
                type="number"
                label="Match Threshold (0-10)"
                value={settings.match_threshold}
                onChange={(e) =>
                  handleChange('match_threshold', parseFloat(e.target.value))
                }
                inputProps={{ min: 0, max: 10, step: 0.1 }}
                helperText="Minimum score required to create a match"
                sx={{ mb: 2 }}
              />

              <Typography variant="body2" color="textSecondary">
                Matching considers: Technical Skills (30%), Work Profile (20%), 
                Specialization (15%), Discipline (10%), Grade (10%), Location (10%), 
                Non-technical Skills (5%)
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        {/* Quick Guide */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Quick Setup Guide
              </Typography>

              <Typography variant="body2" component="div">
                <ol style={{ paddingLeft: '20px' }}>
                  <li>Create a Google Sheet with 3 tabs: Bench, Demand, Output</li>
                  <li>Add column headers as shown above</li>
                  <li>Fill Bench tab with candidate data</li>
                  <li>Fill Demand tab with job requirements</li>
                  <li>Share with service account (Editor permission)</li>
                  <li>Copy the sheet URL</li>
                  <li>Paste it above and click "Save Settings"</li>
                  <li>Go to "Sync Data" to import</li>
                  <li>Go to "Matches" to run AI matching</li>
                  <li>Results appear in UI and Output tab!</li>
                </ol>
              </Typography>

              <Divider sx={{ my: 2 }} />

              <Typography variant="body2" color="textSecondary">
                <strong>Example URL:</strong>
                <br />
                <code style={{ fontSize: '11px' }}>
                  https://docs.google.com/spreadsheets/d/
                  <span style={{ color: '#2196f3' }}>1abc123xyz...</span>/edit
                </code>
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        {/* Save Button */}
        <Grid item xs={12}>
          <Box display="flex" justifyContent="flex-end">
            <Button
              variant="contained"
              color="primary"
              size="large"
              startIcon={saving ? <CircularProgress size={20} /> : <SaveIcon />}
              onClick={handleSave}
              disabled={saving}
            >
              {saving ? 'Saving...' : 'Save Settings'}
            </Button>
          </Box>
        </Grid>
      </Grid>
    </Box>
  );
}
