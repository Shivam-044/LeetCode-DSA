/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

bool hasCycle(struct ListNode *head) {
    struct ListNode *current = head;
    
    while (current) {
        if (current->val == INT_MIN) {
            return true;
        }
        current->val = INT_MIN;
        current = current->next;
    }
    
    return false;
}