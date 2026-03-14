import axios from 'axios';
import { sendMessage } from '../services/meta';


const ACCESS_TOKEN = process.env.ACCESS_TOKEN;

export async function handleMessage(message: any, phoneNumberId: string): Promise<void> {
    const from = message.from;
    const messageBody = message.text?.body || '';

    // Add your message handling logic here
    console.log(`Message from ${from}: ${messageBody}`);

    // Example: echo the message back
    await sendMessage(from, `You said: ${messageBody}`, phoneNumberId);
}
