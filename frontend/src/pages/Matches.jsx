import { useState, useEffect } from 'react';
import {
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Dialog,
  DialogActions,
  DialogContent,
  DialogContentText,
  DialogTitle,
  LinearProgress,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TextField,
  Typography,
} from '@mui/material';
import {
  PlayArrow as PlayArrowIcon,
  Refresh as RefreshIcon,
  Email as EmailIcon,
} from '@mui/icons-material';
import { toast } from 'react-toastify';
import { matchingAPI } from '../api/services';

export default function Matches() {
  const [loading, setLoading] = useState(true);
  const [matches, setMatches] = useState([]);
  const [runDialogOpen, setRunDialogOpen] = useState(false);
  const [running, setRunning] = useState(false);
  const [threshold, setThreshold] = useState(6.0);
  const [sendNotifications, setSendNotifications] = useState(true);

  useEffect(() => {
    loadMatches();
  }, []);

  const loadMatches = async () => {
    try {
      setLoading(true);
      const response = await matchingAPI.getAll(0, 1000);
      setMatches(response.data);
    } catch (error) {
      toast.error('Failed to load matches');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const handleRunMatching = async () => {
    try {
      setRunning(true);
      setRunDialogOpen(false);
      
      const response = await matchingAPI.runMatching(threshold, sendNotifications);
      
      toast.success(
        `Matching completed! ${response.data.matches_created} new matches created.`
      );
      
      // Reload matches
      await loadMatches();
    } catch (error) {
      toast.error('Failed to run matching algorithm');
      console.error(error);
    } finally {
      setRunning(false);
    }
  };

  const getScoreColor = (score) => {
    if (score >= 8) return 'success';
    if (score >= 6) return 'primary';
    if (score >= 4) return 'warning';
    return 'error';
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
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4" component="h1">
          Matches
        </Typography>
        <Box>
          <Button
            variant="outlined"
            startIcon={<RefreshIcon />}
            onClick={loadMatches}
            sx={{ mr: 2 }}
            disabled={running}
          >
            Refresh
          </Button>
          <Button
            variant="contained"
            color="primary"
            startIcon={<PlayArrowIcon />}
            onClick={() => setRunDialogOpen(true)}
            disabled={running}
          >
            Run Matching
          </Button>
        </Box>
      </Box>

      {running && (
        <Box mb={3}>
          <Card>
            <CardContent>
              <Typography variant="body1" gutterBottom>
                Running matching algorithm...
              </Typography>
              <LinearProgress />
            </CardContent>
          </Card>
        </Box>
      )}

      <Card>
        <CardContent>
          <TableContainer component={Paper}>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell><strong>Candidate</strong></TableCell>
                  <TableCell><strong>Email</strong></TableCell>
                  <TableCell><strong>Project</strong></TableCell>
                  <TableCell><strong>Overall Score</strong></TableCell>
                  <TableCell><strong>Skills</strong></TableCell>
                  <TableCell><strong>Location</strong></TableCell>
                  <TableCell><strong>Grade</strong></TableCell>
                  <TableCell><strong>Discipline</strong></TableCell>
                  <TableCell><strong>Notification</strong></TableCell>
                  <TableCell><strong>Reasoning</strong></TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {matches.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={10} align="center">
                      <Typography variant="body2" color="textSecondary" py={4}>
                        No matches found. Click "Run Matching" to generate matches.
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  matches.map((match, index) => (
                    <TableRow key={match.id || `match-${index}`}>
                      <TableCell>{match.candidate_name || 'N/A'}</TableCell>
                      <TableCell>{match.candidate_email || 'N/A'}</TableCell>
                      <TableCell>{match.project_name || match.demand_id || 'N/A'}</TableCell>
                      <TableCell>
                        <Chip
                          label={match.match_score ? `${match.match_score.toFixed(1)}/10` : 'N/A'}
                          color={getScoreColor(match.match_score || 0)}
                          size="small"
                        />
                      </TableCell>
                      <TableCell>
                        <Chip
                          label={match.skills_match_score ? match.skills_match_score.toFixed(1) : 'N/A'}
                          size="small"
                          variant="outlined"
                        />
                      </TableCell>
                      <TableCell>
                        <Chip
                          label={match.location_match_score ? match.location_match_score.toFixed(1) : 'N/A'}
                          size="small"
                          variant="outlined"
                        />
                      </TableCell>
                      <TableCell>
                        <Chip
                          label={match.grade_match_score ? match.grade_match_score.toFixed(1) : 'N/A'}
                          size="small"
                          variant="outlined"
                        />
                      </TableCell>
                      <TableCell>
                        <Chip
                          label={match.discipline_match_score ? match.discipline_match_score.toFixed(1) : 'N/A'}
                          size="small"
                          variant="outlined"
                        />
                      </TableCell>
                      <TableCell>
                        {match.notification_sent ? (
                          <Chip
                            icon={<EmailIcon />}
                            label="Sent"
                            color="success"
                            size="small"
                          />
                        ) : (
                          <Chip label="Pending" size="small" />
                        )}
                      </TableCell>
                      <TableCell>
                        <Typography variant="body2" sx={{ maxWidth: 300 }}>
                          {match.reasoning || match.candidate_summary_to_dm || 'No reasoning provided'}
                        </Typography>
                      </TableCell>
                    </TableRow>
                  ))
                )}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>

      {/* Run Matching Dialog */}
      <Dialog open={runDialogOpen} onClose={() => setRunDialogOpen(false)}>
        <DialogTitle>Run Matching Algorithm</DialogTitle>
        <DialogContent>
          <DialogContentText>
            Configure the matching parameters. The system will analyze all bench
            candidates and match them to open demands based on their skills and
            requirements.
          </DialogContentText>
          <TextField
            autoFocus
            margin="dense"
            label="Match Threshold (0-10)"
            type="number"
            fullWidth
            variant="outlined"
            value={threshold}
            onChange={(e) => setThreshold(parseFloat(e.target.value))}
            inputProps={{ min: 0, max: 10, step: 0.1 }}
            helperText="Minimum score required to create a match"
            sx={{ mt: 2 }}
          />
          <Box mt={2}>
            <Typography variant="body2" gutterBottom>
              Send email notifications to matched candidates?
            </Typography>
            <Box display="flex" gap={1}>
              <Button
                variant={sendNotifications ? 'contained' : 'outlined'}
                onClick={() => setSendNotifications(true)}
              >
                Yes
              </Button>
              <Button
                variant={!sendNotifications ? 'contained' : 'outlined'}
                onClick={() => setSendNotifications(false)}
              >
                No
              </Button>
            </Box>
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setRunDialogOpen(false)}>Cancel</Button>
          <Button
            onClick={handleRunMatching}
            variant="contained"
            color="primary"
          >
            Run Matching
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
}

