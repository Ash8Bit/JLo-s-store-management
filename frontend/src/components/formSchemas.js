export const schemas = {
  customers: [
    { name: 'full_name', label: 'Full Name', type: 'text' },
    { name: 'address', label: 'Address', type: 'text', required: false },
    { name: 'phone_number', label: 'Phone Number', type: 'tel' },
    { name: 'status', label: 'Status', type: 'select', default: 'Active', options: ['Active', 'VIP', 'Flagged'] }
  ],

  inventory_items: [
    { name: 'name', label: 'Item Name', type: 'text' },
    { name: 'sku_or_asset_id', label: 'SKU / Asset ID', type: 'text' },
    { name: 'category', label: 'Category', type: 'select', default: 'Dresses', options: ['Dresses', 'Rental', 'Accessories', 'Others'] },
    { name: 'item_type', label: 'Type', type: 'select', default: 'Retail', options: ['Retail', 'Rental'] },
    { name: 'available_qty', label: 'Available Qty', type: 'number', default: 1 },
    { name: 'low_stock_threshold', label: 'Low Stock Threshold', type: 'number', default: 5 },
    { name: 'rental_state', label: 'Rental State', type: 'select', default: 'Available', options: ['Available', 'Rented', 'Cleaning', 'Maintenance'] },
    { name: 'cost_price', label: 'Cost Price', type: 'number', step: '0.01' },
    { name: 'selling_or_rental_price', label: 'Selling / Rental Price', type: 'number', step: '0.01' }
  ],

  // Pass fetched customers & items as dynamic options when opening the modal
  appointments: (customers, items) => [
    { name: 'customer_id', label: 'Customer', type: 'select', options: customers.map(c => ({ value: c.id, label: c.full_name })) },
    { name: 'inventory_item_id', label: 'Item', type: 'select', options: items.map(i => ({ value: i.id, label: i.name })) },
    { name: 'appointment_type', label: 'Type', type: 'select', default: 'Fitting', options: ['Fitting', 'Pickup', 'Return'] },
    { name: 'appointment_date', label: 'Date & Time', type: 'datetime-local' },
    { name: 'status', label: 'Status', type: 'select', default: 'Scheduled', options: ['Scheduled', 'Completed', 'No-Show', 'Cancelled'] },
    { name: 'notes', label: 'Notes', type: 'text', required: false }
  ]
};