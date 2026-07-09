import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import React from "react";
import { render } from "react-email";

import {
  AutoReplyEmail,
  ContactNotificationEmail,
} from "./components.mjs";

const outputDir = path.resolve(
  "cv_backend/email_service/templates/email_service",
);

const templates = [
  ["contact_notification.html", React.createElement(ContactNotificationEmail)],
  ["auto_reply.html", React.createElement(AutoReplyEmail)],
];

await mkdir(outputDir, { recursive: true });

for (const [filename, component] of templates) {
  const html = await render(component, { pretty: true });
  await writeFile(path.join(outputDir, filename), `${html}\n`, "utf8");
}
