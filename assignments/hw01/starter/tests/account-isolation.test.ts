import {test} from 'vitest';
import fc from 'fast-check';

test.todo('account-isolation property: replace this placeholder with a meaningful system property');
// Generator example only; it is not a property and earns no assessment credit.
export const accountName=fc.stringMatching(/^[a-z][a-z0-9]{2,12}$/);
