import axios from 'axios';
const ACCESS_TOKEN = process.env.ACCESS_TOKEN;
const META_API_URL = process.env.META_API_URL;


export async function sendMessage(to: string, message: string, phoneNumberId: string): Promise<void> {
    const url = `${META_API_URL}${phoneNumberId}/messages`;
    const headers = {
        Authorization: `Bearer ${ACCESS_TOKEN}`,
        'Content-Type': 'application/json'
    };
    const payload = {
        messaging_product: 'whatsapp',
        to,
        type: "text",
        text: { body: message },
        // template: {
        //     name: "order_confirmation",
        //     language: {
        //         code: "en"
        //     },
        //     components: [{
        //         type: "body",
        //         parameters: [
        //             {
        //                 "type": "text",
        //                 "parameter_name": "first_name",
        //                 "text": "Shailesh"
        //             },
        //             {
        //                 "type": "text",
        //                 "parameter_name": "order_number",
        //                 "text": "John Doe"
        //             }
        //         ]
        //     }]

        // }
    };

    try {
        const response = await axios.post(url, payload, { headers });
        if (response.status !== 200) {
            console.error(`Failed to send message to ${to}. Response: ${response.status} ${response.statusText}`);
        } else {
            console.log(`Message sent to ${to}.`);
        }
    } catch (error) {
        console.error(`Failed to send message to ${to}. Error:`, error);
    }
}