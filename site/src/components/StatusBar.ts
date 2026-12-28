export class StatusBar {
  el = document.createElement('div');
  constructor(parent: HTMLElement) { this.el.className='sub'; parent.append(this.el); }
  set(text:string){ this.el.textContent=text; }
}
