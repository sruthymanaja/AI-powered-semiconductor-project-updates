import { Card, CardContent, Typography } from "@mui/material";
import { Timeline, TimelineItem, TimelineSeparator, TimelineDot, TimelineConnector, TimelineContent } from "@mui/lab";
import "./ResultCard.css";

const asList = (val) => {
  if (!val) return [];
  if (Array.isArray(val)) return val;
  return [val];
};

const ResultCard = ({ data }) => {
  if (!data) return null;

  return (
    <Card className="result-card">
      <CardContent className="result-card__content">

        <Typography className="result-card__title">{data.project_name}</Typography>

        <Typography className="result-card__section">
          <b>Status:</b> {data.current_status}
        </Typography>

        <Typography className="result-card__section">
          <b>EPC:</b> {asList(data.epc).join(", ") || data.epc}
        </Typography>

        <Typography className="result-card__section">
          <b>Designers:</b> {asList(data.designers).join(", ") || data.designers}
        </Typography>

        <Typography className="result-card__section">
          <b>Confidence:</b>
          <span className="result-card__badge">{data.confidence_score}</span>
        </Typography>

        <Typography className="result-card__section"><b>Timeline:</b></Typography>
        <Timeline sx={{ pl: 0, py: 0 }}>
          {asList(data.timeline).map((t, i, arr) => (
            <TimelineItem key={i} sx={{ '&::before': { display: 'none' } }}>
              <TimelineSeparator>
                <TimelineDot />
                {i < arr.length - 1 && <TimelineConnector />}
              </TimelineSeparator>
              <TimelineContent>{t}</TimelineContent>
            </TimelineItem>
          ))}
        </Timeline>

        <Typography className="result-card__section"><b>Key Updates:</b></Typography>
        <ul className="result-card__list">
          {asList(data.key_updates).map((u, i) => <li key={i}>{u}</li>)}
        </ul>

        {asList(data.sources).length > 0 && (
          <>
            <Typography className="result-card__section"><b>Sources:</b></Typography>
            <ul className="result-card__list result-card__sources">
              {asList(data.sources).map((s, i) => (
                <li key={i}>
                  <a href={s} target="_blank" rel="noreferrer">{s}</a>
                </li>
              ))}
            </ul>
          </>
        )}

      </CardContent>
    </Card>
  );
};

export default ResultCard;
