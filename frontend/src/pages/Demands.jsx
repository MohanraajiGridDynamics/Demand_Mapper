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
import { demandsAPI } from '../api/services';

export default function Demands() {
  const [loading, setLoading] = useState(true);
  const [demands, setDemands] = useState([]);

  useEffect(() => {
    loadDemands();
  }, []);

  const loadDemands = async () => {
    try {
      setLoading(true);
      const response = await demandsAPI.getAll();
      setDemands(response.data);
    } catch (error) {
      toast.error('Failed to load demands');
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
          Demands
        </Typography>
        <Box>
          <Button
            variant="outlined"
            startIcon={<RefreshIcon />}
            onClick={loadDemands}
            sx={{ mr: 2 }}
          >
            Refresh
          </Button>
          <Button
            variant="contained"
            startIcon={<AddIcon />}
            onClick={() => toast.info('Use Sync Data page to import from Google Sheets')}
          >
            Add Demand
          </Button>
        </Box>
      </Box>

      <Card>
        <CardContent>
          <TableContainer component={Paper}>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell><strong>Project</strong></TableCell>
                  <TableCell><strong>Discipline</strong></TableCell>
                  <TableCell><strong>Grade</strong></TableCell>
                  <TableCell><strong>Location</strong></TableCell>
                  <TableCell><strong>Positions</strong></TableCell>
                  <TableCell><strong>Status</strong></TableCell>
                  <TableCell><strong>Required Skills</strong></TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {demands.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={7} align="center">
                      <Typography variant="body2" color="textSecondary" py={4}>
                        No demands found. Use the Sync Data page to import from Google Sheets.
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  demands.map((demand, index) => (
                    <TableRow key={demand.id || `demand-${index}`}>
                      <TableCell>{demand.project_name || demand.id || 'N/A'}</TableCell>
                      <TableCell>{demand.required_discipline || demand.discipline || 'N/A'}</TableCell>
                      <TableCell>{demand.required_grade || demand.grades || 'N/A'}</TableCell>
                      <TableCell>{demand.location || 'N/A'}</TableCell>
                      <TableCell>{demand.positions_count || 1}</TableCell>
                      <TableCell>
                        <Chip
                          label={demand.status || 'open'}
                          color={demand.status === 'open' ? 'success' : 'default'}
                          size="small"
                        />
                      </TableCell>
                      <TableCell>
                        <Box display="flex" gap={0.5} flexWrap="wrap">
                          {demand.required_skills && Array.isArray(demand.required_skills) ? (
                            <>
                              {demand.required_skills.slice(0, 3).map((skill, idx) => (
                                <Chip key={idx} label={skill} size="small" variant="outlined" />
                              ))}
                              {demand.required_skills.length > 3 && (
                                <Chip
                                  label={`+${demand.required_skills.length - 3}`}
                                  size="small"
                                  variant="outlined"
                                />
                              )}
                            </>
                          ) : (
                            <Typography variant="body2" color="textSecondary">
                              {demand.technical_skills || 'N/A'}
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

