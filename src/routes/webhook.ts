import express from 'express';
import webhook from '../controllers/webhook';
import { handleMessage } from '../controllers/chatBot';

const router = express.Router();

router.get('/', webhook.verifyToken);
router.post('/', async (req, res) => {
    try {
        const body = req.body;
        console.log('Webhook received:', JSON.stringify(body, null, 2));

        const data = body.entry;
        if (data) {
            for (const entry of data) {
                for (const change of entry.changes || []) {
                    const value = change.value || {};
                    const phoneNumberId = value.metadata?.phone_number_id;
                    const messageData = value.messages || [];

                    for (const message of messageData) {
                        await handleMessage(message, phoneNumberId);
                    }
                }
            }
        }

        res.status(200).json({ received: true });
    } catch (err) {
        console.error('Error processing webhook:', err);
        res.sendStatus(500);
    }
});


export default router;