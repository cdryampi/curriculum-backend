import React from "react";
import {
  Body,
  Container,
  Head,
  Heading,
  Hr,
  Html,
  Link,
  Preview,
  Section,
  Text,
} from "react-email";

const e = React.createElement;

const bodyStyle = {
  backgroundColor: "#0f172a",
  color: "#111827",
  fontFamily:
    "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
  margin: 0,
  padding: "32px 12px",
};

const containerStyle = {
  backgroundColor: "#ffffff",
  borderRadius: "18px",
  boxShadow: "0 18px 45px rgba(15, 23, 42, 0.24)",
  margin: "0 auto",
  maxWidth: "620px",
  overflow: "hidden",
};

const headerStyle = {
  background: "linear-gradient(135deg, #2563eb 0%, #7c3aed 100%)",
  color: "#ffffff",
  padding: "30px 34px",
};

const eyebrowStyle = {
  color: "#bfdbfe",
  fontSize: "12px",
  fontWeight: 700,
  letterSpacing: "0.14em",
  margin: "0 0 10px",
  textTransform: "uppercase",
};

const headingStyle = {
  color: "#ffffff",
  fontSize: "28px",
  lineHeight: "1.18",
  margin: 0,
};

const contentStyle = {
  padding: "30px 34px",
};

const labelStyle = {
  color: "#64748b",
  fontSize: "12px",
  fontWeight: 700,
  letterSpacing: "0.08em",
  margin: "0 0 6px",
  textTransform: "uppercase",
};

const textStyle = {
  color: "#334155",
  fontSize: "16px",
  lineHeight: "1.65",
  margin: "0 0 18px",
};

const messageBoxStyle = {
  backgroundColor: "#f8fafc",
  border: "1px solid #e2e8f0",
  borderRadius: "14px",
  color: "#0f172a",
  fontSize: "16px",
  lineHeight: "1.7",
  margin: "10px 0 22px",
  padding: "18px 20px",
  whiteSpace: "pre-wrap",
};

const buttonStyle = {
  backgroundColor: "#2563eb",
  borderRadius: "999px",
  color: "#ffffff",
  display: "inline-block",
  fontSize: "15px",
  fontWeight: 700,
  padding: "13px 22px",
  textDecoration: "none",
};

const footerStyle = {
  color: "#94a3b8",
  fontSize: "13px",
  lineHeight: "1.5",
  margin: "20px 0 0",
};

export function ContactNotificationEmail() {
  return e(
    Html,
    { lang: "es" },
    e(Head),
    e(
      Body,
      { style: bodyStyle },
      e(Preview, null, "Nuevo mensaje desde yampi.eu"),
      e(
        Container,
        { style: containerStyle },
        e(
          Section,
          { style: headerStyle },
          e(Text, { style: eyebrowStyle }, "Nuevo contacto"),
          e(Heading, { as: "h1", style: headingStyle }, "Alguien quiere hablar contigo")
        ),
        e(
          Section,
          { style: contentStyle },
          e(Text, { style: labelStyle }, "Nombre"),
          e(Text, { style: textStyle }, "{{ name }}"),
          e(Text, { style: labelStyle }, "Email"),
          e(Text, { style: textStyle }, "{{ email }}"),
          e(Text, { style: labelStyle }, "Mensaje"),
          e(Text, { style: messageBoxStyle }, "{{ message }}"),
          e(
            Link,
            {
              href: "mailto:{{ email }}?subject=Re:%20Mensaje%20desde%20yampi.eu",
              style: buttonStyle,
            },
            "Responder directamente"
          ),
          e(Hr, { style: { borderColor: "#e2e8f0", margin: "28px 0 18px" } }),
          e(
            Text,
            { style: footerStyle },
            "Mensaje enviado desde el formulario de contacto de ",
            e(Link, { href: "{{ site_url }}", style: { color: "#2563eb" } }, "yampi.eu"),
            "."
          )
        )
      )
    )
  );
}

export function AutoReplyEmail() {
  return e(
    Html,
    { lang: "es" },
    e(Head),
    e(
      Body,
      { style: bodyStyle },
      e(Preview, null, "He recibido tu mensaje. Te responderé pronto."),
      e(
        Container,
        { style: containerStyle },
        e(
          Section,
          { style: headerStyle },
          e(Text, { style: eyebrowStyle }, "Mensaje recibido"),
          e(Heading, { as: "h1", style: headingStyle }, "Gracias por escribir, {{ name }}")
        ),
        e(
          Section,
          { style: contentStyle },
          e(Text, { style: textStyle }, "{{ default_message }}"),
          e(Text, { style: labelStyle }, "Tu mensaje"),
          e(Text, { style: messageBoxStyle }, "{{ message }}"),
          e(
            Link,
            { href: "{{ site_url }}", style: buttonStyle },
            "Volver a yampi.eu"
          ),
          e(Hr, { style: { borderColor: "#e2e8f0", margin: "28px 0 18px" } }),
          e(
            Text,
            { style: footerStyle },
            "Este email se ha generado automáticamente. No respondas a este correo; usaré tu dirección para contestarte personalmente."
          )
        )
      )
    )
  );
}
