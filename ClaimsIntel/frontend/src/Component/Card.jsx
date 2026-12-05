export default function Card({ title, children }) {
  return (
    <section style={{ border: "1px solid #ddd", borderRadius: 8, padding: 16 }}>
      <h2>{title}</h2>
      {children}
    </section>
  );
}
