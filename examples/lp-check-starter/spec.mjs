// Replace these examples with independently expected results from your LP.
export default {
  widths: [390, 1280],
  input: '区画を選ぶ',
  action: '受取場所を表示',
  output: '#directions',
  transfer: '案内文',
  cases: [
    {select: 'A', expected: '北門の棚 A'},
    {select: 'B', expected: '裏庭の棚 B'},
  ],
};
