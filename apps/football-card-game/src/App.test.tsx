import React from 'react';
import ReactDOM from 'react-dom';
import { act } from 'react-dom/test-utils';
import App from './App';

test('renders the football strategy interface', () => {
  const container = document.createElement('div');
  document.body.appendChild(container);
  act(() => {
    ReactDOM.render(<App />, container);
  });
  expect(container.textContent).toContain('Football Strategy Game');
  ReactDOM.unmountComponentAtNode(container);
  container.remove();
});
