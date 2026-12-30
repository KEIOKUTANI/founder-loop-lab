# The calculator showed the right answer and copied the wrong one

Founder Loop Lab · Engineering Note 003

A calculator can display the correct total while its Copy button still returns the previous result. A visual check sees the updated total. Testing the interaction requires an expected value and a read of the clipboard after the second calculation.

We evaluated this kind of check in two exploratory runs of 20 fictional industries each. Every run used 20 clean and 20 deliberately defective variants at six viewport widths. We counted each page and rule once across widths. Basic checks covered axe, horizontal overflow, and nonempty output and copy. The expanded checks added explicit expectations for brand and behavior. The second run also used a direct contrast calculation for opaque colors.

| Run | Basic checks | Expanded checks | False alarms in either condition |
|---|---:|---:|---:|
| 916 | 8 of 60 seeded defects | 53 of 60 | 0 of 260 negative judgments |
| 919 | 25 of 80 seeded defects | 80 of 80 | 0 of 240 negative judgments |

We used UI UX Pro Max to get design recommendations. Its CLI received the brief and no page data, so there is no detection rate to compare against the browser checks.

The expanded checks caught more seeded failures and produced more alerts. Layouts and expectations shared related specifications. Every faulty page in the second run contained a contrast defect. These results describe coverage of the seeded examples. Review time and accuracy on independently authored sites remain unmeasured.

For a landing page with a calculator, test two distinct inputs at a mobile width. Specify the expected display and copied value for each. Use a fixture authored independently of the implementation when possible.
