import { models } from "@web/../tests/web_test_helpers";

export class MailComposeMessage extends models.ServerModel {
    _name = "mail.compose.message";

    action_send_mail() {
        return {
            type: "ir.actions.client",
            tag: "action_send_mail_callback",
            params: {
                record_name: "Mitchell Admin",
            },
        };
    }
}
