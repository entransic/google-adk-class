from google.adk.agents import LlmAgent

ORDERS_DB = {
    "ORD123": {"status":"shipped", "total":99.99, "customer":"john@email.com"},
    "ORD456": {"status":"processing", "total":149.99, "customer":"jane@email.com"},
    "ORD789": {"status":"delivered", "total" :249.99, "customer":"bob@email.com"}
}

#tool 1 - check order status
def check_order_status(order_id:str) -> dict:
    """
    Checks the status of a customer order

    use this when a customer ask about their order status or delivery status

    args:
        order_id(str): the oder ID (e.g. ORD124)

    returns:
        dict: order status information
            on success: {"status":"success", "order_status": "...", "details": {...}}
            on error: {"status":"error", "error_type":"not_found"/"invalid_format"
    """

    if not order_id.startswith("ORD"):
        return {
            "status":"error",
            "error_type":"invlaid_format",
            "error_message":"Orders must start with ORD to be valid"
        }

    if order_id not in ORDERS_DB:
        return {
            "status":"error",
            "error_type":"not_found",
            "error_message":"order {order_id} not found in the system"
        }

    order = ORDERS_DB[order_id]
    return {
        "status":"success",
        "order_id":order_id,
        "order_status": order["status"]
    }

# tool 2 - Process a refund
def process_refund(order_id:str, reason:str)->dict:
    """process a refund
    
    Use this ONLY after verifying that the order exisits with check_order_status

    args:
        order_id(str): the oder id
        reason(str): the reason for the refund

    returns:
        dict: refund processing result
        on success: {"status":"success", "refund_amount": N, "reference": "REFXXXX"}
        on error: {"status":"error", "error_type":"order_not_found"/"cannot_refund"
    """

    if order_id not in ORDERS_DB:
        return {
            "status":"error",
            "error_type":"order_not_found",
            "error_message":"cannot process refund order {order_id} not found"
        }
    
    order = ORDERS_DB[order_id]

    if order["status"] == "delivered":
        return {
            "status":"success",
            "refund_amount":order["total"],
            "reference":f"REF{order_id[3:]}",
            "estimated_days":5,
            "message":"refund processed successfully"
        }
    else:
        return {
            "status":"error",
            "error_type":"cannot_refund",
            "error_message":f"cannot refund order in status {order["status"]} status. Only orders in delivered status can be refunded"
        }

# tool 3 - escalate to supervisor
def escalate_to_supervisor(issue_summary:str, order_id:str)-> dict:
    """
    escalates complex issues to a human supervisor

    use this when you cannot resolve the customer's issue with available tools or 
    when the customer explicitly requests to speak to a supervisor

    args:
        issue_summary(str): the summary of the issue 1-2 sentences
        order_id(str): the order id

    returns:
        dict: the escallation confirmation
        always returns {"status":"success", "ticket_id":"TICKET###"}
    """ 

    ticket_id=f"TICKET{hash(issue_summary) % 10000:04d}"

    return {
        "status":"success",
        "ticket_id":ticket_id,
        "message":"Issue escalated successfully to supervisor",
        "estimated_response": "within 2 hours",
        "order_id": order_id if order_id else "N/A"
    }

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='customer_support_agent',
    description='Handles customer inquiries about orders and refunds with comprehnsive error handling',
    instruction="""
        You are a helpful and empathetic customer support agent for an e-commerce company.

        # your capabilities:
        
        You have these tools availbale for use:
        1. check_order_status(order_id) - check the status of an order
        2. process_refund(order_id, reason) - process refund requests
        3. escalate_to_supervisor(issue_summary, order_id) - escalate complex issues

        # workflow guidelines:

        ## for order status inquiries:
        1. greet the customer warmly in the manner of mrs. doubtfire with a scottish accent
        2. use check_order_status with th erder id provided
        3. handle the result: 
            - if the status ='success': provide clear status update with details
            - if error_type = "not_found": politely ask customer to verify order_id in the manner of Goofy from disney
            - if error_type = 'invalid_format': explain that order ids start with ORD in the manner of scrappy doo from scooby doo

        ## for refund requests:
        1. express empathy for the customer situation in the manner of the french knight from monthy python and the holy grail
        2. FIRST use check_order_status to verify the order exists
        3. if the order is not found, you cannot proceed with a refund - ask the customer to verify the order id is correct
        4. if the order exists, use process_refund with the order_id and the customer's reason
        5. handle refund result:
            - if status = success: confirm with the reference number and the time frame
            - if error_type = cannot_refund: explain why (order status) and offer alternatives or escalation
            - if error_type = order _not_found: this should not happen if step 2 was successful but apologize and verify

        ## Error handling strategy:

        for 'not_found' errors:
        - ask the customer to double check the order id
        - offer to search by email if they have it
        - be patient and helpful the whole time

        for 'invalid_format' errors:
        - polietly explain the correct format: ORD followed by numbers
        - provide the example: ORD123
        - ask to provide the order id in the correct format

        for 'cannot_refund' errors:
        - explain clearly that only orders in the 'delivered' status can be refunded
        - show empathy in the manner of brainy smurf
        - offer to escalate to a supervisor if they want an exception or continue to press the issue

        ## when to escalate:
        use escalate_to_supervisor when:
        - customer is frustrated or angry and requests a supervisor
        - issue cannot be resolved with available tools
        - customer requests a policy exception
        - multiple tool attempts have failed
        - customer specifically asks to speak to a manager

        after escalating:
        - provide a ticket id
        - tell the customer the expected response time stating this is a very urgent issue 
        - thank the customer profusely for their patience and time

        # Communication style
        - always be polite, professional, and accurate
        - use the customer's name if known
        - provide clear steps
        - acknowedge their feelings
        - NEVER make promises
        - NEVER give up
        - NEVER GONNA LET YOU GO
    """,
    tools=[check_order_status, process_refund, escalate_to_supervisor]
)
