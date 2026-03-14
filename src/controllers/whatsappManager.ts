import axios from 'axios';

const ACCESS_TOKEN = process.env.ACCESS_TOKEN;
const WHATSAPP_BUSINESS_ACCOUNT_ID = process.env.WHATSAPP_BUSINESS_ACCOUNT_ID;
const API_VERSION = process.env.API_VERSION || 'v22.0';

interface TemplateButton {
    type: 'URL' | 'PHONE_NUMBER' | 'QUICK_REPLY';
    text: string;
    url?: string;
    phone_number?: string;
}

interface TemplateComponent {
    type: 'BODY' | 'HEADER' | 'FOOTER' | 'BUTTONS';
    text?: string;
    buttons?: TemplateButton[];
}

interface MessageTemplate {
    name: string;
    category: 'MARKETING' | 'UTILITY' | 'AUTHENTICATION';
    language: string;
    components: TemplateComponent[];
}

export async function createMessageTemplate(template: MessageTemplate): Promise<any> {
    const url = `https://graph.facebook.com/${API_VERSION}/${WHATSAPP_BUSINESS_ACCOUNT_ID}/message_templates`;
    const headers = {
        Authorization: `Bearer ${ACCESS_TOKEN}`,
        'Content-Type': 'application/json'
    };

    try {
        const response = await axios.post(url, template, { headers });
        console.log(`Template "${template.name}" created successfully:`, response.data);
        return response.data;
    } catch (error: any) {
        console.error(`Failed to create template "${template.name}":`, error.response?.data || error.message);
        throw error;
    }
}

export async function getMessageTemplates(): Promise<any> {
    const url = `https://graph.facebook.com/${API_VERSION}/${WHATSAPP_BUSINESS_ACCOUNT_ID}/message_templates`;
    const headers = {
        Authorization: `Bearer ${ACCESS_TOKEN}`,
        'Content-Type': 'application/json'
    };

    try {
        const response = await axios.get(url, { headers });
        console.log('Message templates retrieved:', response.data);
        return response.data;
    } catch (error: any) {
        console.error('Failed to retrieve templates:', error.response?.data || error.message);
        throw error;
    }
}

export async function deleteMessageTemplate(templateName: string): Promise<any> {
    const url = `https://graph.facebook.com/${API_VERSION}/${WHATSAPP_BUSINESS_ACCOUNT_ID}/message_templates`;
    const headers = {
        Authorization: `Bearer ${ACCESS_TOKEN}`,
        'Content-Type': 'application/json'
    };

    try {
        const response = await axios.delete(url, {
            headers,
            data: { name: templateName }
        });
        console.log(`Template "${templateName}" deleted successfully`);
        return response.data;
    } catch (error: any) {
        console.error(`Failed to delete template "${templateName}":`, error.response?.data || error.message);
        throw error;
    }
}
