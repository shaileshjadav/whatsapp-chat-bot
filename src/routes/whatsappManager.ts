import express from 'express';
import { createMessageTemplate, getMessageTemplates, deleteMessageTemplate } from '../controllers/whatsappManager';

const router = express.Router();

// Template management routes
router.post('/templates/create', async (req, res) => {
    try {
        const template = req.body;
        const result = await createMessageTemplate(template);
        res.status(201).json(result);
    } catch (err) {
        console.error('Error creating template:', err);
        res.status(500).json({ error: 'Failed to create template' });
    }
});

router.get('/templates', async (req, res) => {
    try {
        const templates = await getMessageTemplates();
        res.status(200).json(templates);
    } catch (err) {
        console.error('Error retrieving templates:', err);
        res.status(500).json({ error: 'Failed to retrieve templates' });
    }
});

router.delete('/templates/:name', async (req, res) => {
    try {
        const { name } = req.params;
        const result = await deleteMessageTemplate(name);
        res.status(200).json(result);
    } catch (err) {
        console.error('Error deleting template:', err);
        res.status(500).json({ error: 'Failed to delete template' });
    }
});
export default router;