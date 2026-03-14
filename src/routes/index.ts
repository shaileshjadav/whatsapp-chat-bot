import express, { Request, Response } from 'express';
import webhookRoutes from './webhook';
import whatsappManager from './whatsappManager';

const router = express.Router();

router.get('/', (req: Request, res: Response) => {
    res.status(200).json({ status: 'ok', message: 'Server is running' });
});

router.use('/webhook', webhookRoutes);
router.use('/wp', whatsappManager);

export default router;
