import { useState } from 'react';
import {
  Box,
  Button,
  Card,
  CardContent,
  CircularProgress,
  Grid,
  LinearProgress,
  Typography,
  Alert,
  AlertTitle,
} from '@mui/material';
import {
  CloudSync as CloudSyncIcon,
  People as PeopleIcon,
  Work as WorkIcon,
} from '@mui/icons-material';
import { toast } from 'react-toastify';
import { syncAPI } from '../api/services';

export default function SyncData() {
  const [syncing, setSyncing] = useState({
    candidates: false,
    demands: false,
    all: false,
  });
  const [lastSync, setLastSync] = useState({
    candidates: null,
    demands: null,
  });

  const handleSyncCandidates = async () => {
    try {
      setSyncing({ ...syncing, candidates: true });
      const response = await syncAPI.syncCandidates();
      
      toast.success(
        `Successfully synced ${response.data.synced} candidates from Google Sheets!`
      );
      
      setLastSync({ ...lastSync, candidates: new Date() });
    } catch (error) {
      toast.error(
        'Failed to sync candidates. Please check your Google Sheets configuration.'
      );
      console.error(error);
    } finally {
      setSyncing({ ...syncing, candidates: false });
    }
  };

  const handleSyncDemands = async () => {
    try {
      setSyncing({ ...syncing, demands: true });
      const response = await syncAPI.syncDemands();
      
      toast.success(
        `Successfully synced ${response.data.synced} demands from Google Sheets!`
      );
      
      setLastSync({ ...lastSync, demands: new Date() });
    } catch (error) {
      toast.error(
        'Failed to sync demands. Please check your Google Sheets configuration.'
      );
      console.error(error);
    } finally {
      setSyncing({ ...syncing, demands: false });
    }
  };

  const handleSyncAll = async () => {
    try {
      setSyncing({ ...syncing, all: true });
      const response = await syncAPI.syncAll();
      
      toast.success(
        `Successfully synced ${response.data.candidates_synced} candidates and ${response.data.demands_synced} demands!`
      );
      
      const now = new Date();
      setLastSync({ candidates: now, demands: now });
    } catch (error) {
      toast.error(
        'Failed to sync data. Please check your Google Sheets configuration.'
      );
      console.error(error);
    } finally {
      setSyncing({ ...syncing, all: false });
    }
  };

  const SyncCard = ({ title, description, icon, onSync, loading, lastSyncTime }) => (
    <Card sx={{ height: '100%' }}>
      <CardContent>
        <Box display="flex" alignItems="center" mb={2}>
          <Box
            sx={{
              backgroundColor: '#1976d2',
              borderRadius: 2,
              p: 1.5,
              mr: 2,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
            }}
          >
            {icon}
          </Box>
          <Typography variant="h6">{title}</Typography>
        </Box>
        
        <Typography variant="body2" color="textSecondary" paragraph>
          {description}
        </Typography>

        {lastSyncTime && (
          <Typography variant="caption" color="textSecondary" display="block" mb={2}>
            Last synced: {lastSyncTime.toLocaleString()}
          </Typography>
        )}

        <Button
          variant="contained"
          fullWidth
          onClick={onSync}
          disabled={loading}
          startIcon={loading ? <CircularProgress size={20} /> : <CloudSyncIcon />}
        >
          {loading ? 'Syncing...' : 'Sync Now'}
        </Button>

        {loading && (
          <Box mt={2}>
            <LinearProgress />
          </Box>
        )}
      </CardContent>
    </Card>
  );

  return (
    <Box>
      <Typography variant="h4" component="h1" gutterBottom>
        Sync Data from Google Sheets
      </Typography>
      
      <Typography variant="body1" color="textSecondary" paragraph>
        Import candidate and demand data from your Google Sheet (Bench and Demand tabs). 
        The system will download CVs from links and extract skills automatically.
      </Typography>

      <Alert severity="warning" sx={{ mb: 2 }}>
        <AlertTitle>Configuration Required</AlertTitle>
        Before syncing, configure your Google Sheet URL in <strong>Settings</strong>.
        Your sheet must have <strong>Bench</strong> and <strong>Demand</strong> tabs with the correct columns.
      </Alert>

      <Alert severity="info" sx={{ mb: 3 }}>
        <AlertTitle>Privacy Notice</AlertTitle>
        The system automatically filters out sensitive information (account details,
        personal information, etc.) before processing data. Only skills, requirements,
        and technical information are used for matching.
      </Alert>

      <Grid container spacing={3} mb={3}>
        <Grid item xs={12}>
          <SyncCard
            title="Sync All Data (Bench + Demand)"
            description="Import candidates from Bench tab and demands from Demand tab. CVs will be downloaded automatically from provided links. This may take a few minutes depending on the number of candidates."
            icon={<CloudSyncIcon sx={{ fontSize: 32, color: 'white' }} />}
            onSync={handleSyncAll}
            loading={syncing.all}
            lastSyncTime={
              lastSync.candidates && lastSync.demands
                ? new Date(
                    Math.max(lastSync.candidates.getTime(), lastSync.demands.getTime())
                  )
                : null
            }
          />
        </Grid>
      </Grid>

      <Card>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            Google Sheets Setup Instructions
          </Typography>
          
              <Typography variant="body2" component="div" color="textSecondary">
                <ol>
                  <li>
                    <strong>Bench Tab:</strong> Name | Work_Profile | Specialization | Discipline | Grade | Location | CV Link
                  </li>
                  <li>
                    <strong>Demand Tab:</strong> Id | Confidence_level | Work_Profile | Specialization | Discipline | Grades | Risk_status | Location | Requirements | Comment | Technical_skills | Non_technical_skills | English_Level | Practice
                  </li>
                  <li>
                    <strong>Output Tab:</strong> Will be auto-generated with match results
                  </li>
                  <li>
                    Share your sheet with the service account email (from credentials.json) with <strong>Editor</strong> permission
                  </li>
                  <li>
                    CV Link should point to Google Drive, Google Docs, or direct PDF links
                  </li>
                </ol>
              </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}

