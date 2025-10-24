import { useState, useEffect } from 'react';
import {
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material';
import { Add as AddIcon, Refresh as RefreshIcon } from '@mui/icons-material';
import { toast } from 'react-toastify';
import { candidatesAPI } from '../api/services';

export default function Candidates() {
  const [loading, setLoading] = useState(true);
  const [candidates, setCandidates] = useState([]);

  useEffect(() => {
    loadCandidates();
  }, []);

  const loadCandidates = async () => {
    try {
      setLoading(true);
      const response = await candidatesAPI.getAll();
      setCandidates(response.data);
    } catch (error) {
      toast.error('Failed to load candidates');
      console.error(error);
    } finally {
      setLoading(false);
    }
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
          Candidates
        </Typography>
        <Box>
          <Button
            variant="outlined"
            startIcon={<RefreshIcon />}
            onClick={loadCandidates}
            sx={{ mr: 2 }}
          >
            Refresh
          </Button>
          <Button
            variant="contained"
            startIcon={<AddIcon />}
            onClick={() => toast.info('Use Sync Data page to import from Google Sheets')}
          >
            Add Candidate
          </Button>
        </Box>
      </Box>

      <Card>
        <CardContent>
          <TableContainer component={Paper}>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell><strong>Name</strong></TableCell>
                  <TableCell><strong>Email</strong></TableCell>
                  <TableCell><strong>Discipline</strong></TableCell>
                  <TableCell><strong>Grade</strong></TableCell>
                  <TableCell><strong>Location</strong></TableCell>
                  <TableCell><strong>Experience</strong></TableCell>
                  <TableCell><strong>Status</strong></TableCell>
                  <TableCell><strong>Skills</strong></TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {candidates.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={8} align="center">
                      <Typography variant="body2" color="textSecondary" py={4}>
                        No candidates found. Use the Sync Data page to import from Google Sheets.
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  candidates.map((candidate, index) => (
                    <TableRow key={candidate.id || `candidate-${index}`}>
                      <TableCell>{candidate.name || 'N/A'}</TableCell>
                      <TableCell>{candidate.email || 'N/A'}</TableCell>
                      <TableCell>{candidate.discipline || 'N/A'}</TableCell>
                      <TableCell>{candidate.grade || 'N/A'}</TableCell>
                      <TableCell>{candidate.location || 'N/A'}</TableCell>
                      <TableCell>{candidate.experience_years ? `${candidate.experience_years} years` : 'N/A'}</TableCell>
                      <TableCell>
                        <Chip
                          label={candidate.availability_status || 'bench'}
                          color={candidate.availability_status === 'bench' ? 'success' : 'default'}
                          size="small"
                        />
                      </TableCell>
                      <TableCell>
                        <Box display="flex" gap={0.5} flexWrap="wrap">
                          {candidate.skills && Array.isArray(candidate.skills) ? (
                            <>
                              {candidate.skills.slice(0, 3).map((skill, idx) => (
                                <Chip key={idx} label={skill} size="small" variant="outlined" />
                              ))}
                              {candidate.skills.length > 3 && (
                                <Chip
                                  label={`+${candidate.skills.length - 3}`}
                                  size="small"
                                  variant="outlined"
                                />
                              )}
                            </>
                          ) : (
                            <Typography variant="body2" color="textSecondary">
                              {candidate.specialization || 'N/A'}
                            </Typography>
                          )}
                        </Box>
                      </TableCell>
                    </TableRow>
                  ))
                )}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>
    </Box>
  );
}

