// <img src="/x.png" /> em comentário não conta; #ff0000 também não
import { t } from "@/content/pt-BR";
export function Card({ title }: Props) {
  const ref = useRef<HTMLDivElement>(null);
  return (
    <section>
      <img src="/a.png" alt="" />
      <label>{t.name} <input name="nome" /></label>
      <input type="file" accept="image/*" aria-label={t.photo} />
      <div className="ease-in-out transition-colors scale-95 w-full grid-cols-[1fr_auto]">{title}</div>
      <Button aria-label={t.close} onClick={close}><X /></Button>
      <a href="#add">{t.add}</a>
      <Pressable style={({ pressed }) => [s.b, pressed && s.p, { flex: 1, padding: space.md }]} onPress={go} />
      {/* ui-lint-ignore slop-gradient: cor oficial da marca do cliente */}
      <div className="from-purple-500" />
    </section>
  );
}
