export function PageStub({ title, spec }: { title: string; spec: string }) {
  return (
    <section className="section bg-hero-radial pt-36">
      <div className="container text-center">
        <span className="eyebrow">Coming in {spec}</span>
        <h1 className="mt-4 text-display-lg">{title}</h1>
      </div>
    </section>
  );
}
