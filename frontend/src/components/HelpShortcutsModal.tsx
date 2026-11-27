import Dialog from './Dialog'

const GROUPS: [string, [string[], string][]][] = [
  ['Playback', [
    [['Space'], 'Play or pause'],
    [['←', '→'], 'Previous or next step'],
    [['Home', 'End'], 'First or last step'],
  ]],
  ['Panels', [
    [['C'], 'Code'],
    [['V'], 'Variables, input and call stack'],
    [['E'], 'Notes and measured growth'],
    [['Q'], 'Quiz'],
  ]],
  ['Workbench', [
    [['/'], 'Search algorithms'],
    [['B'], 'Show or hide the algorithm list'],
    [['?'], 'This list'],
    [['Esc'], 'Close a dialog'],
  ]],
]

export default function HelpShortcutsModal({ open, onClose }: { open: boolean; onClose: () => void }) {
  return (
    <Dialog open={open} onClose={onClose} title="Keyboard shortcuts" width="max-w-md">
      <div className="flex flex-col gap-5">
        {GROUPS.map(([name, rows]) => (
          <section key={name}>
            <h3 className="label-caps mb-1.5">{name}</h3>
            <dl>
              {rows.map(([keys, what]) => (
                <div key={what} className="flex items-center justify-between gap-4 border-b border-rule py-2 last:border-0">
                  <dt className="text-[15px] text-ink">{what}</dt>
                  <dd className="flex gap-1">{keys.map(k => <kbd key={k} className="kbd">{k}</kbd>)}</dd>
                </div>
              ))}
            </dl>
          </section>
        ))}
      </div>
    </Dialog>
  )
}
