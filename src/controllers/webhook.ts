import { Request, Response, NextFunction } from 'express';

class Webhook {

    verifyToken = (req: Request, res: Response, next: NextFunction) => {
        try {
            const mode = req.query['hub.mode'];
            const token = req.query['hub.verify_token'];
            const challenge = req.query['hub.challenge'];

            if (mode === 'subscribe' && token === 'wp-chat-bot') {
                console.log('Webhook verified successfully!');
                return res.status(200).send(challenge);
            }

            console.log('Webhook verification failed');
            return res.sendStatus(403);
        } catch (err) {
            return next(err);
        }
    }

    handleWebhook = (req: Request, res: Response, next: NextFunction) => {
        try {
            const body = req.body;
            console.log('Webhook received:', JSON.stringify(body, null, 2));
            res.status(200).json({ received: true });
        } catch (err) {
            console.error('Error processing webhook:', err);
            res.sendStatus(500);
        }
    }
}

export default new Webhook();