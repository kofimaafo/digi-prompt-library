// Netlify function entry point. Requires the environment variables documented in
// vibe-coding/playground/service/README.md. Disabled unless VCP_ENABLED is exactly "true".
import { handle } from '../vcp/handler.mjs';

export default async (req, context) => handle(req, context, process.env, fetch);
export const config = { path: '/.netlify/functions/vcp-assist', rateLimit: { windowLimit: 10, windowSize: 60, aggregateBy: ['ip'] } };
